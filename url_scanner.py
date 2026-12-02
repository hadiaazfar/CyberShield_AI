
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit
import ipaddress
import re
import time

import requests


# -----------------------------------
# CONFIGURATION
# -----------------------------------

ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "data"
FEED_PATH = DATA_DIR / "openphish_feed.txt"

OPENPHISH_FEED_URL = "https://openphish.com/feed.txt"

FEED_REFRESH_SECONDS = 12 * 60 * 60

SHORTENERS = {
    "bit.ly",
    "tinyurl.com",
    "t.co",
    "is.gd",
    "cutt.ly",
    "rb.gy",
    "shorturl.at",
    "ow.ly",
    "buff.ly",
    "rebrand.ly",
}

SUSPICIOUS_TLDS = {
    ".zip",
    ".mov",
    ".click",
    ".top",
    ".work",
    ".country",
}


# -----------------------------------
# URL NORMALIZATION
# -----------------------------------

def normalize_url(raw_url):

    raw_url = raw_url.strip()

    if not raw_url:
        raise ValueError("Please enter a URL.")

    if any(char.isspace() for char in raw_url):
        raise ValueError("URL must not contain spaces.")

    if not re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*://", raw_url):
        raw_url = "https://" + raw_url

    parsed = urlsplit(raw_url)

    if parsed.scheme.lower() not in ("http", "https"):
        raise ValueError("Only HTTP and HTTPS URLs are supported.")

    if not parsed.hostname:
        raise ValueError("Invalid URL: hostname is missing.")

    if parsed.username or parsed.password:
        raise ValueError("URLs containing embedded login credentials are not supported.")

    try:
        parsed.port
    except ValueError:
        raise ValueError("Invalid URL port.")

    hostname = parsed.hostname.lower().rstrip(".")

    if not hostname:
        raise ValueError("Invalid hostname.")

    normalized = urlunsplit((
        parsed.scheme.lower(),
        parsed.netloc.lower(),
        parsed.path or "/",
        parsed.query,
        ""
    ))

    return normalized, parsed, hostname


# -----------------------------------
# OPENPHISH THREAT FEED
# -----------------------------------

def get_openphish_feed():

    DATA_DIR.mkdir(parents=True, exist_ok=True)

    # Reuse a recent local copy.
    if FEED_PATH.exists():

        age = time.time() - FEED_PATH.stat().st_mtime

        if age < FEED_REFRESH_SECONDS:

            try:
                return set(
                    line.strip()
                    for line in FEED_PATH.read_text(
                        encoding="utf-8"
                    ).splitlines()
                    if line.strip()
                ), "Cached feed"

            except OSError:
                pass

    # Download an updated community feed.
    try:

        response = requests.get(
            OPENPHISH_FEED_URL,
            timeout=15,
            headers={
                "User-Agent": "CyberShieldAI/1.0"
            }
        )

        response.raise_for_status()

        feed_urls = {
            line.strip()
            for line in response.text.splitlines()
            if line.strip().startswith(("http://", "https://"))
        }

        if not feed_urls:
            raise ValueError("The threat feed returned no URLs.")

        FEED_PATH.write_text(
            "\n".join(sorted(feed_urls)),
            encoding="utf-8"
        )

        return feed_urls, "Fresh feed"

    except Exception as error:

        # If internet access fails, use an existing older feed.
        if FEED_PATH.exists():

            try:

                old_urls = {
                    line.strip()
                    for line in FEED_PATH.read_text(
                        encoding="utf-8"
                    ).splitlines()
                    if line.strip()
                }

                if old_urls:
                    return old_urls, (
                        "Cached feed (refresh failed: "
                        + str(error)
                        + ")"
                    )

            except OSError:
                pass

        return None, "Threat feed unavailable: " + str(error)


# -----------------------------------
# URL STRUCTURE ANALYSIS
# -----------------------------------

def inspect_url(parsed, hostname, normalized_url):

    findings = []

    if parsed.scheme.lower() == "http":
        findings.append(
            "The URL uses HTTP instead of encrypted HTTPS."
        )

    if "@" in parsed.netloc:
        findings.append(
            "The URL contains an @ symbol, which can disguise its destination."
        )

    if hostname.startswith("xn--") or ".xn--" in hostname:
        findings.append(
            "The domain contains punycode, which can be used in lookalike domains."
        )

    try:

        ipaddress.ip_address(hostname)

        findings.append(
            "The website uses a direct IP address instead of a normal domain."
        )

    except ValueError:
        pass

    if len(hostname) > 50:
        findings.append(
            "The domain name is unusually long."
        )

    if hostname.count(".") >= 4:
        findings.append(
            "The domain contains many subdomains."
        )

    if hostname in SHORTENERS:
        findings.append(
            "This is a URL-shortening service that can hide the final destination."
        )

    if any(hostname.endswith(tld) for tld in SUSPICIOUS_TLDS):
        findings.append(
            "The domain uses a TLD sometimes associated with suspicious links."
        )

    if re.search(
        r"(login|verify|update|secure|account|banking|password|wallet)",
        normalized_url,
        re.IGNORECASE
    ):
        findings.append(
            "The URL contains words commonly used in account-verification or credential-themed links."
        )

    if len(normalized_url) > 150:
        findings.append(
            "The URL is unusually long."
        )

    if re.search(r"%[0-9a-fA-F]{2}", normalized_url):
        findings.append(
            "The URL contains encoded characters that deserve inspection."
        )

    return findings


# -----------------------------------
# MAIN URL SCANNER
# -----------------------------------

def scan_url(raw_url):

    normalized_url, parsed, hostname = normalize_url(raw_url)

    findings = inspect_url(
        parsed,
        hostname,
        normalized_url
    )

    feed, feed_status = get_openphish_feed()

    if feed is None:

        reputation = "UNAVAILABLE"

    elif normalized_url in feed:

        reputation = "MALICIOUS"

    else:

        reputation = "NOT_LISTED"

    # Final result is based on evidence.
    if reputation == "MALICIOUS":

        verdict = "MALICIOUS"

    elif findings:

        verdict = "SUSPICIOUS"

    elif reputation == "NOT_LISTED":

        verdict = "NO_KNOWN_THREAT_FOUND"

    else:

        verdict = "INCONCLUSIVE"

    return {
        "url": normalized_url,
        "domain": hostname,
        "protocol": parsed.scheme.upper(),
        "reputation": reputation,
        "verdict": verdict,
        "findings": findings,
        "feed_status": feed_status,
        "checked_at": time.strftime(
            "%Y-%m-%d %H:%M:%S"
        )
    }


from pathlib import Path
import json

import phonenumbers
from phonenumbers import PhoneNumberFormat, PhoneNumberType


# -----------------------------------
# CONFIGURATION
# -----------------------------------

ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "data"
REPORTS_FILE = DATA_DIR / "phone_reports.json"

DEFAULT_REGION = "PK"


# -----------------------------------
# DATABASE HELPERS
# -----------------------------------

def load_reports():

    DATA_DIR.mkdir(parents=True, exist_ok=True)

    if not REPORTS_FILE.exists():
        return {}

    try:
        with open(REPORTS_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    except (json.JSONDecodeError, OSError):
        return {}


def save_reports(reports):

    DATA_DIR.mkdir(parents=True, exist_ok=True)

    with open(REPORTS_FILE, "w", encoding="utf-8") as file:
        json.dump(reports, file, indent=4)


# -----------------------------------
# PHONE NUMBER VALIDATION
# -----------------------------------

def parse_phone_number(raw_number, region=DEFAULT_REGION):

    if not isinstance(raw_number, str):
        raise ValueError("Please enter a valid phone number.")

    raw_number = raw_number.strip()

    if not raw_number:
        raise ValueError("Please enter a phone number.")

    try:
        number = phonenumbers.parse(raw_number, region)

    except phonenumbers.NumberParseException as error:
        raise ValueError(f"Could not parse this number: {error}")

    return number


# -----------------------------------
# NUMBER TYPE
# -----------------------------------

def get_number_type(number):

    number_type = phonenumbers.number_type(number)

    types = {
        PhoneNumberType.MOBILE: "Mobile",
        PhoneNumberType.FIXED_LINE: "Fixed line",
        PhoneNumberType.FIXED_LINE_OR_MOBILE: "Fixed line or mobile",
        PhoneNumberType.TOLL_FREE: "Toll-free",
        PhoneNumberType.PREMIUM_RATE: "Premium-rate",
        PhoneNumberType.SHARED_COST: "Shared-cost",
        PhoneNumberType.VOIP: "VoIP",
        PhoneNumberType.PERSONAL_NUMBER: "Personal number",
        PhoneNumberType.PAGER: "Pager",
        PhoneNumberType.UAN: "Universal access number",
        PhoneNumberType.VOICEMAIL: "Voicemail",
        PhoneNumberType.UNKNOWN: "Unknown"
    }

    return types.get(number_type, "Unknown")


# -----------------------------------
# PHONE SCANNER
# -----------------------------------

def scan_phone(raw_number, region=DEFAULT_REGION):

    number = parse_phone_number(raw_number, region)

    possible = phonenumbers.is_possible_number(number)
    valid = phonenumbers.is_valid_number(number)

    formatted_number = phonenumbers.format_number(
        number,
        PhoneNumberFormat.INTERNATIONAL
    )

    e164_number = phonenumbers.format_number(
        number,
        PhoneNumberFormat.E164
    )

    country_code = number.country_code

    region_code = phonenumbers.region_code_for_number(number)

    phone_type = get_number_type(number)

    reports = load_reports()

    report_data = reports.get(
        e164_number,
        {"count": 0, "categories": {}}
    )

    report_count = report_data.get("count", 0)

    if not possible or not valid:

        verdict = "INVALID_NUMBER"

    elif report_count > 0:

        verdict = "COMMUNITY_REPORTED"

    else:

        verdict = "NO_LOCAL_REPORTS"

    return {
        "number": formatted_number,
        "e164": e164_number,
        "country_code": country_code,
        "region": region_code,
        "number_type": phone_type,
        "possible": possible,
        "valid": valid,
        "report_count": report_count,
        "categories": report_data.get("categories", {}),
        "verdict": verdict
    }


# -----------------------------------
# COMMUNITY SPAM REPORTING
# -----------------------------------

def report_spam_number(
    raw_number,
    category="Unwanted or suspicious call",
    region=DEFAULT_REGION
):

    if not isinstance(category, str) or not category.strip():
        raise ValueError("Please provide a valid report category.")

    number = parse_phone_number(raw_number, region)

    if not phonenumbers.is_valid_number(number):
        raise ValueError(
            "Cannot report this number because it is not valid."
        )

    e164_number = phonenumbers.format_number(
        number,
        PhoneNumberFormat.E164
    )

    reports = load_reports()

    if e164_number not in reports:

        reports[e164_number] = {
            "count": 0,
            "categories": {}
        }

    # Increment total report count
    reports[e164_number]["count"] += 1

    # Increment selected category count
    categories = reports[e164_number]["categories"]

    categories[category] = categories.get(category, 0) + 1

    # Save updated reports
    save_reports(reports)

    return reports[e164_number]["count"]

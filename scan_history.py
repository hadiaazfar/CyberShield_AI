
import json
from pathlib import Path
from datetime import datetime

HISTORY_FILE = Path("data/scan_history.json")


def load_history():
    HISTORY_FILE.parent.mkdir(parents=True, exist_ok=True)

    if not HISTORY_FILE.exists():
        return []

    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return []


def save_scan(scan_type, scanned_input, verdict):
    history = load_history()

    record = {
        "scan_type": scan_type,
        "scanned_input": str(scanned_input),
        "verdict": verdict,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    history.insert(0, record)

    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump(history, file, indent=4, ensure_ascii=False)



def get_statistics():
    history = load_history()

    return {
        "total": len(history),

        "safe": sum(
            1 for item in history
            if item.get("verdict", "").upper() in [
                "HAM", "SAFE", "NO_KNOWN_THREAT_FOUND",
                "NO_LOCAL_REPORTS"
            ]
        ),

        "suspicious": sum(
            1 for item in history
            if item.get("verdict", "").upper() in [
                "SUSPICIOUS", "COMMUNITY_REPORTED", "SPAM"
            ]
        ),

        "malicious": sum(
            1 for item in history
            if item.get("verdict", "").upper() in [
                "MALICIOUS", "PHISHING", "BLACKLISTED"
            ]
        )
    }

   

    return {
        "total": len(history),
        "safe": sum(
            1 for item in history
            if item["verdict"] in ["HAM", "SAFE", "NO_KNOWN_THREAT_FOUND", "NO_LOCAL_REPORTS"]
        ),
        "suspicious": sum(
            1 for item in history
            if item["verdict"] in ["SUSPICIOUS", "COMMUNITY_REPORTED", "SPAM"]
        ),
        "malicious": sum(
            1 for item in history
            if item["verdict"] in ["MALICIOUS", "PHISHING", "BLACKLISTED"]
        )
    }

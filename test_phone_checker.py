
import pytest
import phone_checker


# -----------------------------------
# TEMPORARY TEST DATABASE
# -----------------------------------

@pytest.fixture
def temporary_reports(tmp_path, monkeypatch):

    data_dir = tmp_path / "data"
    reports_file = data_dir / "phone_reports.json"

    monkeypatch.setattr(phone_checker, "DATA_DIR", data_dir)
    monkeypatch.setattr(phone_checker, "REPORTS_FILE", reports_file)


# -----------------------------------
# PHONE NUMBER PARSING TESTS
# -----------------------------------

def test_parse_phone_number():

    number = phone_checker.parse_phone_number("03001234567")

    assert number.country_code == 92
    assert number.national_number == 3001234567


def test_parse_phone_number_empty():

    with pytest.raises(ValueError, match="Please enter"):
        phone_checker.parse_phone_number("")


def test_parse_phone_number_invalid_type():

    with pytest.raises(ValueError):
        phone_checker.parse_phone_number(None)


# -----------------------------------
# PHONE SCANNER TESTS
# -----------------------------------

def test_scan_phone_returns_result(temporary_reports):

    result = phone_checker.scan_phone("03001234567")

    assert isinstance(result, dict)
    assert result["e164"] == "+923001234567"
    assert result["country_code"] == 92
    assert result["valid"] is True
    assert result["possible"] is True
    assert result["verdict"] == "NO_LOCAL_REPORTS"


def test_scan_phone_invalid_input():

    with pytest.raises(ValueError):
        phone_checker.scan_phone("abc")


def test_get_number_type():

    number = phone_checker.parse_phone_number("03001234567")

    result = phone_checker.get_number_type(number)

    assert isinstance(result, str)
    assert result != ""


# -----------------------------------
# COMMUNITY REPORTING TESTS
# -----------------------------------

def test_report_spam_number(temporary_reports):

    count = phone_checker.report_spam_number(
        "03001234567",
        category="Spam calls"
    )

    assert count == 1

    reports = phone_checker.load_reports()

    assert "+923001234567" in reports

    assert reports["+923001234567"]["count"] == 1

    assert (
        reports["+923001234567"]["categories"]["Spam calls"] == 1
    )


def test_multiple_spam_reports(temporary_reports):

    first_count = phone_checker.report_spam_number(
        "03001234567",
        category="Fraud"
    )

    second_count = phone_checker.report_spam_number(
        "03001234567",
        category="Spam calls"
    )

    assert first_count == 1
    assert second_count == 2

    reports = phone_checker.load_reports()

    assert reports["+923001234567"]["count"] == 2


def test_community_reported_number(temporary_reports):

    phone_checker.report_spam_number(
        "03001234567",
        category="Fraud"
    )

    result = phone_checker.scan_phone("03001234567")

    assert result["verdict"] == "COMMUNITY_REPORTED"
    assert result["report_count"] == 1


def test_report_invalid_number():

    with pytest.raises(ValueError):
        phone_checker.report_spam_number("abc")


# -----------------------------------
# DATABASE TESTS
# -----------------------------------

def test_load_reports_missing_file(temporary_reports):

    reports = phone_checker.load_reports()

    assert reports == {}


def test_save_and_load_reports(temporary_reports):

    sample_data = {
        "+923001234567": {
            "count": 1,
            "categories": {
                "Fraud": 1
            }
        }
    }

    phone_checker.save_reports(sample_data)

    loaded_data = phone_checker.load_reports()

    assert loaded_data == sample_data

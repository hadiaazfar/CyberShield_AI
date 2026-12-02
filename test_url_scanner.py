
import pytest
import url_scanner


def test_normalize_url():
    normalized_url, parsed, hostname = (
        url_scanner.normalize_url("https://Google.com")
    )

    assert "google.com" in normalized_url.lower()
    assert parsed.hostname == "google.com"
    assert hostname == "google.com"


def test_normalize_url_adds_https():
    normalized_url, parsed, hostname = (
        url_scanner.normalize_url("google.com")
    )

    assert normalized_url.startswith("https://")
    assert parsed.scheme == "https"
    assert hostname == "google.com"


def test_scan_url_returns_result(monkeypatch):
    monkeypatch.setattr(
        url_scanner,
        "get_openphish_feed",
        lambda: ([], "Test feed disabled")
    )

    result = url_scanner.scan_url("https://google.com")

    assert isinstance(result, dict)
    assert "verdict" in result
    assert "findings" in result
    assert "url" in result
    assert "feed_status" in result


def test_scan_url_invalid_input():
    with pytest.raises(ValueError):
        url_scanner.scan_url("not a valid url")


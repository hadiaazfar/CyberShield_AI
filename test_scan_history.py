
import json
import scan_history


def test_load_history_empty_file(tmp_path, monkeypatch):
    history_file = tmp_path / "history.json"
    monkeypatch.setattr(scan_history, "HISTORY_FILE", history_file)

    assert scan_history.load_history() == []


def test_save_scan(tmp_path, monkeypatch):
    history_file = tmp_path / "history.json"
    monkeypatch.setattr(scan_history, "HISTORY_FILE", history_file)

    scan_history.save_scan("SMS", "Congratulations! You won!", "SPAM")

    with open(history_file, "r", encoding="utf-8") as file:
        history = json.load(file)

    assert len(history) == 1
    assert history[0]["scan_type"] == "SMS"
    assert history[0]["scanned_input"] == "Congratulations! You won!"
    assert history[0]["verdict"] == "SPAM"
    assert "timestamp" in history[0]


def test_get_statistics(tmp_path, monkeypatch):
    history_file = tmp_path / "history.json"
    monkeypatch.setattr(scan_history, "HISTORY_FILE", history_file)

    sample_history = [
        {"verdict": "HAM"},
        {"verdict": "SAFE"},
        {"verdict": "SPAM"},
        {"verdict": "SUSPICIOUS"},
        {"verdict": "PHISHING"}
    ]

    history_file.write_text(json.dumps(sample_history), encoding="utf-8")

    stats = scan_history.get_statistics()

    assert stats["total"] == 5
    assert stats["safe"] == 2
    assert stats["suspicious"] == 2
    assert stats["malicious"] == 1

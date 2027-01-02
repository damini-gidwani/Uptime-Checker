import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import check


def test_invalid_url_returns_down():
    result = check.check_site("not-a-valid-url")

    assert result["status"] == "DOWN"
    assert result["code"] is None
    assert result["website"] == "not-a-valid-url"


def test_load_sites_skips_blank_lines(tmp_path, monkeypatch):
    sites_file = tmp_path / "sites.txt"

    sites_file.write_text(
        "https://google.com\n\n  \nhttps://github.com\n",
        encoding="utf-8",
    )

    monkeypatch.setattr(check, "SITES_FILE", str(sites_file))

    result = check.load_sites()

    assert result == ["https://google.com", "https://github.com"]


def test_load_sites_empty_file_raises_error(tmp_path, monkeypatch):
    sites_file = tmp_path / "sites.txt"

    sites_file.write_text("\n  \n", encoding="utf-8")

    monkeypatch.setattr(check, "SITES_FILE", str(sites_file))

    with pytest.raises(ValueError):
        check.load_sites()


def test_save_history_appends_results(tmp_path, monkeypatch):
    history_file = tmp_path / "results" / "history.json"

    monkeypatch.setattr(check, "HISTORY_FILE", str(history_file))

    first_result = {
        "website": "https://google.com",
        "status": "UP",
        "code": 200,
        "response_time_ms": 120.0,
    }

    second_result = {
        "website": "https://github.com",
        "status": "UP",
        "code": 200,
        "response_time_ms": 150.0,
    }

    check.save_history([first_result])
    check.save_history([second_result])

    with history_file.open("r", encoding="utf-8") as file:
        history = json.load(file)

    assert len(history) == 2
    assert history[0]["website"] == "https://google.com"
    assert history[1]["website"] == "https://github.com"
    assert all("timestamp" in item for item in history)

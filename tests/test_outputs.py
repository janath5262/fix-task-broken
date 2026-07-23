import json
from pathlib import Path

REPORT = Path("/app/report.json")


def load_report():
    assert REPORT.exists(), "report.json not found"
    return json.loads(REPORT.read_text())


def test_total_requests():
    """Success criterion 1: Verify total_requests."""
    report = load_report()
    assert report["total_requests"] == 6


def test_unique_ips():
    """Success criterion 2: Verify unique_ips."""
    report = load_report()
    assert report["unique_ips"] == 3


def test_top_path():
    """Success criterion 3: Verify top_path."""
    report = load_report()
    assert report["top_path"] == "/index.html"
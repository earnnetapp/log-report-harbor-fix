import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def load_report() -> dict:
    """Load the submitted report as JSON for criterion-specific assertions."""
    return json.loads(REPORT_PATH.read_text(encoding="utf-8"))


def test_report_schema_and_types():
    """Criterion 1: report.json is valid JSON with exactly the required keys and value types."""
    report = load_report()
    assert set(report) == {"total_requests", "unique_ips", "top_path"}
    assert type(report["total_requests"]) is int
    assert type(report["unique_ips"]) is int
    assert type(report["top_path"]) is str


def test_total_requests():
    """Criterion 2: total_requests equals the six non-empty log lines."""
    report = load_report()
    assert report["total_requests"] == 6


def test_unique_ips():
    """Criterion 3: unique_ips equals the three distinct first-field client IPs."""
    report = load_report()
    assert report["unique_ips"] == 3


def test_top_path():
    """Criterion 4: top_path is the most frequent request path using the stated tie-break rule."""
    report = load_report()
    assert report["top_path"] == "/index.html"

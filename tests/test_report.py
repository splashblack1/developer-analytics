import pytest
from main import PerformanceReport


def test_performance():
    data = [
        {"position": "Dev", "performance": "4.5"},
        {"position": "Dev", "performance": "4.7"},
        {"position": "QA", "performance": "4.2"},
    ]
    report = PerformanceReport()
    result = report.generate_report(data)
    assert result == [["Dev", 4.6], ["QA", 4.2]]


def test_performance_report_empty():
    report = PerformanceReport()
    result = report.generate_report([])
    assert result == []

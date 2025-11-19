import pytest
from main import ReportFactory, PerformanceReport


def test_report_factory_performance():
    report = ReportFactory.get_report("performance")
    assert isinstance(report, PerformanceReport)


def test_report_factory_unknown():
    with pytest.raises(SystemExit):
        ReportFactory.get_report("unknown_report")

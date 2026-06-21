from agent_monitoring.cli import run_monitoring_report


def test_run_monitoring_report_contains_all_sections() -> None:
    report = run_monitoring_report()

    assert "# Production Agent Monitoring Report" in report
    assert "Cost" in report
    assert "Product Analytics" in report
    assert "Quality" in report
    assert "Security" in report

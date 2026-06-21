from agent_monitoring.data_loader import load_agent_runs
from agent_monitoring.quality import QualityMonitor


def test_quality_monitor_passes_good_sample_runs() -> None:
    result = QualityMonitor(minimum_quality_score=0.8).analyze(load_agent_runs())

    assert result.status == "pass"
    assert result.metrics["failed_runs"] == 0
    assert result.metrics["low_quality_runs"] == 0

from agent_monitoring.data_loader import load_agent_runs
from agent_monitoring.product_analytics import ProductAnalyticsMonitor


def test_product_analytics_monitor_summarizes_usage() -> None:
    result = ProductAnalyticsMonitor().analyze(load_agent_runs())

    assert result.metrics["total_runs"] == 3
    assert result.metrics["successful_runs"] == 3
    assert result.metrics["success_rate"] == 1.0
    assert result.metrics["unique_users"] == 2
    assert result.metrics["top_feature"] == "campaign_review"

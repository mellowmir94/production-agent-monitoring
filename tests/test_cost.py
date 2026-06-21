from agent_monitoring.cost import CostMonitor
from agent_monitoring.data_loader import load_agent_runs


def test_cost_monitor_estimates_total_cost() -> None:
    result = CostMonitor().analyze(load_agent_runs())

    assert result.name == "cost"
    assert result.metrics["run_count"] == 3
    assert result.metrics["total_tokens"] == 334
    assert result.metrics["total_cost_usd"] > 0

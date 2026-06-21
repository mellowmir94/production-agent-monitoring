from __future__ import annotations

from agent_monitoring.cost import CostMonitor
from agent_monitoring.data_loader import load_agent_runs
from agent_monitoring.product_analytics import ProductAnalyticsMonitor
from agent_monitoring.quality import QualityMonitor
from agent_monitoring.report import build_production_report
from agent_monitoring.security import SecurityMonitor


def run_monitoring_report() -> str:
    runs = load_agent_runs()
    results = [
        CostMonitor().analyze(runs),
        ProductAnalyticsMonitor().analyze(runs),
        QualityMonitor().analyze(runs),
        SecurityMonitor().analyze(runs),
    ]
    return build_production_report(results).to_markdown()


def main() -> None:
    print(run_monitoring_report())


if __name__ == "__main__":
    main()

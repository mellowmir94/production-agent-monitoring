from __future__ import annotations

from dataclasses import dataclass

from agent_monitoring.models import MonitorResult


@dataclass(frozen=True)
class ProductionReport:
    status: str
    results: list[MonitorResult]

    @property
    def alert_count(self) -> int:
        return sum(len(result.alerts) for result in self.results)

    def to_markdown(self) -> str:
        lines = [
            "# Production Agent Monitoring Report",
            "",
            f"Overall status: **{self.status.upper()}**",
            f"Total alerts: **{self.alert_count}**",
            "",
        ]

        for result in self.results:
            lines.extend(
                [
                    f"## {result.name.replace('_', ' ').title()}",
                    "",
                    f"Status: `{result.status}`",
                    "",
                    "Metrics:",
                ]
            )
            lines.extend(f"- `{key}`: {value}" for key, value in result.metrics.items())
            lines.append("")
            lines.append("Alerts:")
            if result.alerts:
                lines.extend(
                    f"- [{alert.severity}] {alert.message}" for alert in result.alerts
                )
            else:
                lines.append("- none")
            lines.append("")

        return "\n".join(lines)


def build_production_report(results: list[MonitorResult]) -> ProductionReport:
    status = "fail" if any(result.status == "fail" for result in results) else "pass"
    if status == "pass" and any(result.status == "warn" for result in results):
        status = "warn"
    return ProductionReport(status=status, results=results)

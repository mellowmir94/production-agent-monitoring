from __future__ import annotations

from agent_monitoring.models import AgentRun, Alert, MonitorResult


class QualityMonitor:
    def __init__(self, minimum_quality_score: float = 0.8) -> None:
        self.minimum_quality_score = minimum_quality_score

    def analyze(self, runs: list[AgentRun]) -> MonitorResult:
        total_runs = len(runs)
        average_quality = (
            round(sum(run.quality_score for run in runs) / total_runs, 4) if total_runs else 0
        )
        failed_runs = [run for run in runs if not run.success]
        low_quality_runs = [run for run in runs if run.quality_score < self.minimum_quality_score]
        alerts = self._build_alerts(average_quality, failed_runs, low_quality_runs)

        return MonitorResult(
            name="quality",
            status="pass" if not alerts else "warn",
            metrics={
                "average_quality_score": average_quality,
                "failed_runs": len(failed_runs),
                "low_quality_runs": len(low_quality_runs),
                "minimum_quality_score": self.minimum_quality_score,
            },
            alerts=alerts,
        )

    def _build_alerts(
        self,
        average_quality: float,
        failed_runs: list[AgentRun],
        low_quality_runs: list[AgentRun],
    ) -> list[Alert]:
        alerts = []
        if average_quality < self.minimum_quality_score:
            alerts.append(
                Alert(
                    severity="high",
                    category="quality",
                    message=(
                        f"Average quality score {average_quality:.2f} is below "
                        f"{self.minimum_quality_score:.2f}."
                    ),
                )
            )

        if failed_runs:
            alerts.append(
                Alert(
                    severity="medium",
                    category="quality",
                    message=f"{len(failed_runs)} run(s) failed.",
                )
            )

        if low_quality_runs:
            alerts.append(
                Alert(
                    severity="medium",
                    category="quality",
                    message=f"{len(low_quality_runs)} run(s) scored below quality threshold.",
                )
            )

        return alerts

from __future__ import annotations

from collections import Counter

from agent_monitoring.models import AgentRun, Alert, MonitorResult


class ProductAnalyticsMonitor:
    def analyze(self, runs: list[AgentRun]) -> MonitorResult:
        total_runs = len(runs)
        successful_runs = sum(1 for run in runs if run.success)
        unique_users = len({run.user_id for run in runs})
        unique_sessions = len({run.session_id for run in runs})
        feature_usage = Counter(run.feature for run in runs)
        success_rate = round(successful_runs / total_runs, 4) if total_runs else 0
        average_latency_ms = (
            round(sum(run.latency_ms for run in runs) / total_runs, 2) if total_runs else 0
        )

        alerts = []
        if total_runs and success_rate < 0.9:
            alerts.append(
                Alert(
                    severity="medium",
                    category="product",
                    message=f"Success rate {success_rate:.0%} is below 90%.",
                )
            )

        return MonitorResult(
            name="product_analytics",
            status="pass" if not alerts else "warn",
            metrics={
                "total_runs": total_runs,
                "successful_runs": successful_runs,
                "success_rate": success_rate,
                "unique_users": unique_users,
                "unique_sessions": unique_sessions,
                "average_latency_ms": average_latency_ms,
                "top_feature": feature_usage.most_common(1)[0][0] if feature_usage else None,
            },
            alerts=alerts,
        )

from __future__ import annotations

from agent_monitoring.models import AgentRun, Alert, MonitorResult


class CostMonitor:
    def __init__(
        self,
        input_cost_per_1k_tokens: float = 0.000075,
        output_cost_per_1k_tokens: float = 0.0003,
        total_budget_usd: float = 1.0,
        max_cost_per_run_usd: float = 0.1,
    ) -> None:
        self.input_cost_per_1k_tokens = input_cost_per_1k_tokens
        self.output_cost_per_1k_tokens = output_cost_per_1k_tokens
        self.total_budget_usd = total_budget_usd
        self.max_cost_per_run_usd = max_cost_per_run_usd

    def analyze(self, runs: list[AgentRun]) -> MonitorResult:
        run_costs = [self.estimate_run_cost(run) for run in runs]
        total_cost = round(sum(run_costs), 6)
        average_cost = round(total_cost / len(run_costs), 6) if run_costs else 0
        alerts = self._build_alerts(total_cost, run_costs)

        return MonitorResult(
            name="cost",
            status="pass" if not alerts else "warn",
            metrics={
                "total_cost_usd": total_cost,
                "average_cost_per_run_usd": average_cost,
                "total_tokens": sum(run.input_tokens + run.output_tokens for run in runs),
                "run_count": len(runs),
            },
            alerts=alerts,
        )

    def estimate_run_cost(self, run: AgentRun) -> float:
        input_cost = (run.input_tokens / 1000) * self.input_cost_per_1k_tokens
        output_cost = (run.output_tokens / 1000) * self.output_cost_per_1k_tokens
        return round(input_cost + output_cost, 6)

    def _build_alerts(self, total_cost: float, run_costs: list[float]) -> list[Alert]:
        alerts = []
        if total_cost > self.total_budget_usd:
            alerts.append(
                Alert(
                    severity="high",
                    category="cost",
                    message=(
                        f"Total cost ${total_cost:.4f} exceeds budget "
                        f"${self.total_budget_usd:.2f}."
                    ),
                )
            )

        expensive_runs = [cost for cost in run_costs if cost > self.max_cost_per_run_usd]
        if expensive_runs:
            alerts.append(
                Alert(
                    severity="medium",
                    category="cost",
                    message=f"{len(expensive_runs)} run(s) exceeded per-run cost threshold.",
                )
            )

        return alerts

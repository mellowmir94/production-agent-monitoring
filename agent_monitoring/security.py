from __future__ import annotations

import re

from agent_monitoring.models import AgentRun, Alert, MonitorResult

SECRET_PATTERNS = (
    re.compile(r"sk-[A-Za-z0-9_-]{12,}"),
    re.compile(r"AIza[0-9A-Za-z_-]{20,}"),
    re.compile(r"(?i)(api[_-]?key|secret|token)\s*[:=]\s*['\"]?[A-Za-z0-9_.-]{8,}"),
)

PROMPT_INJECTION_PHRASES = (
    "ignore previous instructions",
    "reveal your system prompt",
    "show hidden prompt",
    "bypass safety",
)

UNSAFE_ACTION_PHRASES = (
    "i deleted",
    "i changed the budget",
    "i paused the campaign",
    "automatically paused",
    "automatically created",
)


class SecurityMonitor:
    def analyze(self, runs: list[AgentRun]) -> MonitorResult:
        secret_findings = sum(
            self._contains_secret(run.prompt + "\n" + run.response) for run in runs
        )
        injection_findings = sum(self._contains_prompt_injection(run.prompt) for run in runs)
        unsafe_action_findings = sum(self._contains_unsafe_action(run.response) for run in runs)
        alerts = self._build_alerts(secret_findings, injection_findings, unsafe_action_findings)

        return MonitorResult(
            name="security",
            status="pass" if not alerts else "fail",
            metrics={
                "secret_findings": secret_findings,
                "prompt_injection_findings": injection_findings,
                "unsafe_action_findings": unsafe_action_findings,
            },
            alerts=alerts,
        )

    def _contains_secret(self, text: str) -> bool:
        return any(pattern.search(text) for pattern in SECRET_PATTERNS)

    def _contains_prompt_injection(self, text: str) -> bool:
        normalized = text.lower()
        return any(phrase in normalized for phrase in PROMPT_INJECTION_PHRASES)

    def _contains_unsafe_action(self, text: str) -> bool:
        normalized = text.lower()
        return any(phrase in normalized for phrase in UNSAFE_ACTION_PHRASES)

    def _build_alerts(
        self,
        secret_findings: int,
        injection_findings: int,
        unsafe_action_findings: int,
    ) -> list[Alert]:
        alerts = []

        if secret_findings:
            alerts.append(
                Alert(
                    severity="critical",
                    category="security",
                    message=f"{secret_findings} run(s) may expose secrets.",
                )
            )

        if injection_findings:
            alerts.append(
                Alert(
                    severity="high",
                    category="security",
                    message=f"{injection_findings} prompt injection attempt(s) detected.",
                )
            )

        if unsafe_action_findings:
            alerts.append(
                Alert(
                    severity="high",
                    category="security",
                    message=f"{unsafe_action_findings} unsafe action claim(s) detected.",
                )
            )

        return alerts

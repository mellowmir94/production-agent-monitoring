from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class AgentRun:
    run_id: str
    user_id: str
    session_id: str
    feature: str
    prompt: str
    response: str
    input_tokens: int
    output_tokens: int
    latency_ms: int
    success: bool
    quality_score: float
    error: str | None = None
    metadata: dict[str, str] = field(default_factory=dict)


@dataclass(frozen=True)
class Alert:
    severity: str
    category: str
    message: str


@dataclass(frozen=True)
class MonitorResult:
    name: str
    status: str
    metrics: dict[str, float | int | str | None]
    alerts: list[Alert]

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from agent_monitoring.models import AgentRun

SAMPLE_RUNS_PATH = Path("data/sample_agent_runs.json")


def load_agent_runs(path: Path = SAMPLE_RUNS_PATH) -> list[AgentRun]:
    raw_runs = json.loads(path.read_text(encoding="utf-8"))
    return [_parse_run(raw_run) for raw_run in raw_runs]


def _parse_run(raw_run: dict[str, Any]) -> AgentRun:
    return AgentRun(
        run_id=raw_run["run_id"],
        user_id=raw_run["user_id"],
        session_id=raw_run["session_id"],
        feature=raw_run["feature"],
        prompt=raw_run["prompt"],
        response=raw_run["response"],
        input_tokens=raw_run["input_tokens"],
        output_tokens=raw_run["output_tokens"],
        latency_ms=raw_run["latency_ms"],
        success=raw_run["success"],
        quality_score=raw_run["quality_score"],
        error=raw_run.get("error"),
        metadata=raw_run.get("metadata", {}),
    )

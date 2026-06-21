# Capstone Project

## Goal

Create a unified production monitoring report for AI agent runs.

## Implemented

- Cost monitor
- Product analytics monitor
- Quality monitor
- Security monitor
- Unified markdown report
- Tests
- CI automation

## Run

```bash
python -m agent_monitoring.cli
```

## Production Readiness

The capstone shows a complete monitoring loop:

```text
Agent runs -> monitors -> alerts -> report -> CI checks
```

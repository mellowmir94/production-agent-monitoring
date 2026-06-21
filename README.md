# Production Agent Monitoring

LangChain production agent monitoring project for cost, product analytics, quality, security, evaluations, and operational readiness.

This repo is a course-aligned portfolio project for monitoring production AI agents. It does not require paid APIs or secrets.

## What It Monitors

- Cost: token usage, estimated spend, budget alerts
- Product analytics: sessions, users, success rate, feature usage
- Quality: evaluation scores, failed runs, failure categories
- Security: secret leakage, prompt injection signals, unsafe tool/action claims
- Production readiness: unified report and CI checks

## Architecture

```text
Agent Run Events
  -> Cost Monitor
  -> Product Analytics Monitor
  -> Quality Monitor
  -> Security Monitor
  -> Production Report
  -> CI / Automation
```

## Setup

```bash
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Run

Generate a production monitoring report from sample agent runs:

```bash
python -m agent_monitoring.cli
```

Run checks:

```bash
python -m ruff check .
python -m pytest
```

## Course Modules

- [Module 1 - Monitoring Cost](docs/module-1-monitoring-cost.md)
- [Module 2 - Monitoring Product Analytics](docs/module-2-product-analytics.md)
- [Module 3 - Monitoring Quality](docs/module-3-monitoring-quality.md)
- [Module 4 - Monitoring Security](docs/module-4-monitoring-security.md)
- [Capstone Project](docs/capstone.md)

## Portfolio Value

This project demonstrates that production AI engineering includes more than building an agent. It shows monitoring, evaluation, security checks, automation, and operational reporting.

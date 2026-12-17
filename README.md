# Week 8 - Day 4: Business Operations AI Agent

This project implements the two tasks in the supplied PDF:
- Six business-operation tools, each with a description, JSON schema and risk level.
- Independent unit tests and safe, parameterised, read-only sales queries (the LLM never supplies SQL).
- An agent core with iteration limits, token budget, state, input/output guards, five recorded demo goals, and common-failure handling.
- Bonus: independent tool calls can run in parallel.

## Setup (Windows PowerShell)

```powershell
cd "C:\YOHO\TRAINING\AI AGENTS\week8_day4_firsthalf"
(Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned) ; (& C:\YOHO\TRAINING\PYTHON\.venv\Scripts\Activate.ps1)
python -m pip install -r requirements.txt
python -m pytest -q
python -m app.main
```

The project uses Python's standard library. `pytest` is the only required package.
For a real PostgreSQL connection, optionally install `psycopg[binary]` and set
`DATABASE_URL`. The demo and tests run without PostgreSQL or API credentials.

## Git branch

```powershell
git init
git switch -c feature/ops-agent
git add .
git commit -m "Build business operations AI agent"
```

## Safety notes

- `query_sales_db` accepts only a named report and validated parameters. It uses
  fixed SQL templates and never accepts SQL text.
- The demo database adapter is deterministic and offline. Replace it with a
  read-only PostgreSQL connection for deployment.
- `draft_email` and `update_crm` are mock operations; they do not send or modify
  external systems.
- `fetch_live_data` calls the public Open-Meteo API when enabled; tests inject
  a fake fetcher and do not require internet access.

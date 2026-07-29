# Stock AI Lakehouse POC

A portfolio project demonstrating a modern data engineering stack: ingestion → Databricks
cleaning → dbt-modeled Lakehouse → ML predictions → LLM-generated daily commentary,
orchestrated end-to-end with Airflow.

**Business question this platform answers:**
> Every morning before the market opens, identify the Top 5 NIFTY stocks likely to perform
> well today, and explain why.

## Status
🚧 Milestone 1 of 12 — environment setup in progress.

## Architecture

_Diagram to be added in `docs/architecture/` once Phase 1 is complete._

```
Yahoo Finance (yfinance)
      │
      ▼
Airflow (Docker, self-hosted)
      │
      ▼
Databricks Free Edition (cleaning, feature engineering)
      │
      ▼
Delta Lake — Bronze
      │
      ▼
dbt Core
      │
      ▼
Delta Lake — Silver / Gold
      │
      ▼
ML (XGBoost, Prophet)
      │
      ▼
LLM commentary (Groq / Gemini free tier)
      │
      ▼
Daily Top-5 Report
```

## Repo structure

```
stock-ai-platform/
│
├── docs/            # architecture, diagrams, requirements, ADRs
├── ingestion/        # yfinance pull scripts
├── databricks/        # notebooks, cleaning & feature engineering
├── dbt/            # dbt project: staging / intermediate / marts
├── airflow/         # DAGs
├── ml/             # training & inference scripts
├── prompts/          # LLM prompt templates
├── tests/           # pipeline tests
├── configs/          # config files (non-secret)
├── docker/          # docker-compose and related setup
├── scripts/          # one-off utility scripts
└── data/            # local data during early milestones (raw/processed/sample)
```

## Setup

_Instructions added as each milestone is completed — see `docs/decisions/` for the reasoning
behind tool choices (e.g. Databricks Free Edition instead of Snowflake trial)._

## Tech stack (all free-tier)

- **Ingestion:** yfinance (Python)
- **Orchestration:** Apache Airflow (Docker Compose, self-hosted)
- **Compute/warehouse:** Databricks Free Edition, Delta Lake
- **Transformation:** dbt Core
- **ML:** XGBoost, Prophet, scikit-learn
- **LLM:** Groq / Gemini API (free tier)

Status:
- ✅ Milestone 1
- ✅ Milestone 2
- ✅ Milestone 3
- 🚧 Milestone 4 - Data Ingestion

## License

TBD

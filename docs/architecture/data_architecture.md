# Data Architecture

## End-to-End Flow

Yahoo Finance
    |
    v
Airflow
    |
    v
Raw ingestion
    |
    v
Bronze
    |
    v
Databricks
    |
    v
Silver
    |
    v
DBT
    |
    v
Gold
    |
    v
Machine Learning
    |
    v
Prediction tables
    |
    v
DBT scoring models
    |
    v
AI input mart
    |
    v
OpenAI/OpenRouter
    |
    v
Daily AI Summary

## Responsibilities

### Yahoo Finance

Provides historical and newly available market data.

### Airflow

Orchestrates the complete workflow.

### Databricks

Performs scalable data engineering, cleaning and feature engineering.

### Snowflake

Acts as the analytical warehouse.

### DBT

Owns SQL transformations, dimensional modeling, data tests,
documentation and lineage.

### Machine Learning

Generates stock forecasts and model signals.

### OpenAI/OpenRouter

Converts structured analytical results into a human-readable daily summary.

## Storage Layers

### Bronze

Raw source data with minimal transformation.

### Silver

Validated, cleaned and feature-enriched data.

### Gold

Business-ready analytical models managed primarily through DBT.

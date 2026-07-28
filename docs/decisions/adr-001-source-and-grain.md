# ADR-001: Source and Data Grain

## Status

Accepted

## Decision

Yahoo Finance will be used as the initial market-data source through
the Python `yfinance` package.

The project will ingest:

1. NIFTY 50 index data using `^NSEI`.
2. A configurable subset of NIFTY 50 constituent equities using Yahoo
   Finance `.NS` symbols.

The fundamental price-data grain is:

One instrument + one trading date = one record.

The natural key is:

ticker + trade_date

## Reasoning

The NIFTY 50 index is required as a market benchmark, while individual
constituent stocks are required to generate Top-5 stock candidates.

A limited initial universe keeps the PoC lightweight while preserving an
architecture capable of scaling to the complete NIFTY 50 universe.

The natural key supports incremental ingestion, deduplication and DBT
incremental models.

## Consequences

The ingestion pipeline must maintain a configurable instrument list.

The warehouse must distinguish index instruments from equity instruments.

The pipeline must preserve source data before transformations.

The data model must support historical and incremental ingestion.

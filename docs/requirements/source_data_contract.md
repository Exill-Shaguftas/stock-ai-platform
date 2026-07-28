# Source Data Contract

## Purpose

This document defines the source data required for the Stock AI Platform PoC.

## Primary Source

Yahoo Finance accessed through the Python `yfinance` package.

## Instruments

### Market Benchmark

Yahoo Finance ticker:

`^NSEI`

Represents the NIFTY 50 Index.

### Equity Universe

NSE-listed NIFTY 50 constituent stocks represented using Yahoo Finance `.NS`
ticker symbols.

The initial PoC will use a limited subset of approximately 15 constituents.
The design must support expansion to the full NIFTY 50 universe.

## Historical Data

The initial historical load will retrieve multiple years of daily market data.

## Incremental Data

After the historical load, the pipeline will retrieve newly available trading
data for the configured instrument universe.

## Raw Fields

- ticker
- trade_date
- open
- high
- low
- close
- adj_close
- volume
- ingestion_timestamp
- source

## Grain

One record represents one instrument for one trading date.

Natural key:

`ticker + trade_date`

## Data Quality Expectations

- ticker must not be null
- trade_date must not be null
- ticker + trade_date must be unique
- open must be positive when populated
- high must be positive when populated
- low must be positive when populated
- close must be positive when populated
- high must be greater than or equal to low
- volume must be non-negative
- trade_date must represent a valid market date

## Important Source Considerations

Yahoo Finance is used for this proof of concept and is not treated as a
guaranteed production market-data feed.

The ingestion layer must be designed to handle temporary failures,
missing trading days, and duplicate retrievals.

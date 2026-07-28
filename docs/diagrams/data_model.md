# Data Model

## Core Entities

### dim_instrument

Stores the instrument/security master.

Key:

instrument_key

Important attributes:

- ticker
- symbol
- company_name
- exchange
- instrument_type
- currency
- sector
- is_active

### dim_date

Stores calendar attributes.

Key:

date_key

Important attributes:

- calendar_date
- year
- quarter
- month
- week
- day_of_week
- is_weekend
- is_trading_day

### fct_stock_daily

One row per instrument per trading date.

Key:

instrument_key + trade_date

Measures:

- open
- high
- low
- close
- adj_close
- volume

### fct_stock_features

Contains analytical features used by downstream models.

Examples:

- daily_return
- log_return
- moving averages
- volatility
- RSI
- MACD
- Bollinger Bands

### fct_predictions

Contains model predictions.

Important attributes:

- instrument_key
- prediction_date
- forecast_horizon
- model_name
- predicted_price
- expected_return
- confidence_score

### fct_stock_scores

Combines model and technical signals into a ranking score.

### mart_ai_input

Contains only the structured information required by the LLM.

### daily_ai_summary

Stores the final generated AI analysis.

## Relationships

dim_instrument
    |
    +---- fct_stock_daily
    |
    +---- fct_stock_features
    |
    +---- fct_predictions
    |
    +---- fct_stock_scores

dim_date
    |
    +---- fct_stock_daily
    +---- fct_stock_features
    +---- fct_predictions
    
from datetime import date, timedelta

import pandas as pd
import yfinance as yf


class YahooFinanceDownloader:
    """
    Downloads historical and incremental market data
    from Yahoo Finance.
    """

    @staticmethod
    def _flatten_columns(df: pd.DataFrame) -> pd.DataFrame:
        """Convert MultiIndex columns into a single-level index."""

        if isinstance(df.columns, pd.MultiIndex):
            df.columns = df.columns.get_level_values(0)

        return df

    @staticmethod
    def _standardize_columns(df: pd.DataFrame) -> pd.DataFrame:
        """Rename Yahoo Finance columns to project standard."""

        return df.rename(
            columns={
                "Date": "trade_date",
                "Open": "open",
                "High": "high",
                "Low": "low",
                "Close": "close",
                "Adj Close": "adj_close",
                "Volume": "volume",
                "Ticker": "ticker",
            }
        )

    @staticmethod
    def download_historical(
        ticker: str,
        start_date: str,
        end_date: str,
    ) -> pd.DataFrame:
        """Download historical data for a single ticker."""

        df = yf.download(
            tickers=ticker,
            start=start_date,
            end=end_date,
            auto_adjust=False,
            progress=False,
        )

        # Return empty DataFrame if no data is available.
        if df.empty:
            return pd.DataFrame()

        # Flatten MultiIndex columns returned by newer yfinance versions.
        df = YahooFinanceDownloader._flatten_columns(df)

        # Convert index into a regular column.
        df = df.reset_index()

        # Add ticker column.
        df["Ticker"] = ticker

        # Rename columns to match project schema.
        df = YahooFinanceDownloader._standardize_columns(df)

        # Sort records chronologically.
        df = df.sort_values("trade_date").reset_index(drop=True)

        return df

    @staticmethod
    def download_incremental(
        ticker: str,
        lookback_days: int = 5,
    ) -> pd.DataFrame:
        """Download recent data using a configurable lookback window."""

        end_date = date.today()

        start_date = end_date - timedelta(days=lookback_days)

        return YahooFinanceDownloader.download_historical(
            ticker=ticker,
            start_date=str(start_date),
            end_date=str(end_date),
        )
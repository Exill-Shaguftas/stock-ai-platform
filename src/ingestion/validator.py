import pandas as pd

from src.ingestion.models import ValidationResult


class DataValidator:
    """
    Validates downloaded Yahoo Finance market data.
    """

    REQUIRED_COLUMNS = [
        "trade_date",
        "open",
        "high",
        "low",
        "close",
        "adj_close",
        "volume",
        "ticker",
    ]

    @classmethod
    def validate(
        cls,
        ticker: str,
        dataframe: pd.DataFrame,
    ) -> ValidationResult:

        warnings = []
        errors = []

        if dataframe is None or dataframe.empty:
            errors.append("Downloaded dataframe is empty.")

            return ValidationResult(
                ticker=ticker,
                success=False,
                records_before=0,
                records_after=0,
                warnings=warnings,
                errors=errors,
                dataframe=None,
            )

        df = dataframe.copy()

        records_before = len(df)

        # ------------------------------------------------------------------
        # Required column validation
        # ------------------------------------------------------------------

        missing_columns = [
            column
            for column in cls.REQUIRED_COLUMNS
            if column not in df.columns
        ]

        if missing_columns:
            errors.append(
                f"Missing required columns: {missing_columns}"
            )

        # ------------------------------------------------------------------
        # Duplicate validation
        # ------------------------------------------------------------------

        duplicate_count = df.duplicated(
            subset=["ticker", "trade_date"]
        ).sum()

        if duplicate_count > 0:
            warnings.append(
                f"{duplicate_count} duplicate rows found."
            )

            df = df.drop_duplicates(
                subset=["ticker", "trade_date"],
                keep="last",
            )

        # ------------------------------------------------------------------
        # Missing value validation
        # ------------------------------------------------------------------

        critical_columns = [
            "trade_date",
            "open",
            "high",
            "low",
            "close",
            "volume",
            "ticker",
        ]

        for column in critical_columns:

            null_count = df[column].isna().sum()

            if null_count > 0:
                warnings.append(
                    f"{column} contains {null_count} null values."
                )

        # ------------------------------------------------------------------
        # Business rule validation
        # ------------------------------------------------------------------

        if (df["volume"] < 0).any():
            errors.append("Negative volume detected.")

        if (df["high"] < df["low"]).any():
            errors.append(
                "High price is lower than Low price."
            )

        # ------------------------------------------------------------------
        # Final result
        # ------------------------------------------------------------------

        success = len(errors) == 0

        return ValidationResult(
            ticker=ticker,
            success=success,
            records_before=records_before,
            records_after=len(df),
            warnings=warnings,
            errors=errors,
            dataframe=df if success else None,
        )
from pathlib import Path

import pandas as pd

from src.shared.config import config
from src.ingestion.models import MetadataResult, WriteResult


class BronzeWriter:
    """
    Writes validated and enriched market data
    into a single Bronze parquet file.
    """

    def __init__(self):

        storage = config.get_settings()["storage"]

        self.output_path = (
            Path(storage["bronze_path"])
            / storage["bronze_file_name"]
        )

        self.output_path.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

    def write(
        self,
        metadata_results: list[MetadataResult],
    ) -> WriteResult:

        try:

            successful_frames = [
                result.dataframe
                for result in metadata_results
                if result.success and result.dataframe is not None
            ]

            if not successful_frames:
                return WriteResult(
                    success=False,
                    records_written=0,
                    output_path=str(self.output_path),
                    error="No valid dataframes available for writing.",
                )

            # Merge all downloaded tickers
            new_df = pd.concat(
                successful_frames,
                ignore_index=True,
            )

            # Read existing parquet if available
            if self.output_path.exists():

                existing_df = pd.read_parquet(
                    self.output_path
                )

                final_df = pd.concat(
                    [existing_df, new_df],
                    ignore_index=True,
                )

            else:

                final_df = new_df

            # Remove duplicate market records
            final_df = (
                final_df
                .drop_duplicates(
                    subset=["ticker", "trade_date"],
                    keep="last",
                )
                .sort_values(
                    by=["ticker", "trade_date"]
                )
                .reset_index(drop=True)
            )

            # Write parquet
            final_df.to_parquet(
                self.output_path,
                index=False,
            )

            return WriteResult(
                success=True,
                records_written=len(final_df),
                output_path=str(self.output_path),
            )

        except Exception as ex:

            return WriteResult(
                success=False,
                records_written=0,
                output_path=str(self.output_path),
                error=str(ex),
            )
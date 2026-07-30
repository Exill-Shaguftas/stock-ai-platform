from datetime import datetime
from pathlib import Path

import pandas as pd

from src.shared.config import config
from src.ingestion.models import (
    DownloadResult,
    ValidationResult,
    ManifestResult,
)


class ManifestWriter:
    """
    Maintains a cumulative ingestion manifest.
    """

    def __init__(self):

        storage = config.get_settings()["storage"]

        self.output_path = (
            Path(storage["manifest_path"])
            / storage["manifest_file_name"]
        )

        self.output_path.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

    def write(
        self,
        load_type: str,
        download_results: list[DownloadResult],
        validation_results: list[ValidationResult],
    ) -> ManifestResult:

        try:

            run_timestamp = datetime.utcnow()

            validation_lookup = {
                result.ticker: result
                for result in validation_results
            }

            manifest_rows = []

            for download in download_results:

                validation = validation_lookup.get(download.ticker)

                manifest_rows.append(
                    {
                        "run_timestamp": run_timestamp,
                        "load_type": load_type,
                        "ticker": download.ticker,
                        "download_success": download.success,
                        "validation_success": (
                            validation.success
                            if validation
                            else False
                        ),
                        "records_downloaded": download.records,
                        "records_after_validation": (
                            validation.records_after
                            if validation
                            else 0
                        ),
                        "duration_seconds": download.duration_seconds,
                        "warnings": (
                            "; ".join(validation.warnings)
                            if validation
                            else ""
                        ),
                        "errors": (
                            "; ".join(validation.errors)
                            if validation
                            else download.error or ""
                        ),
                    }
                )

            manifest_df = pd.DataFrame(manifest_rows)

            if self.output_path.exists():

                existing_df = pd.read_parquet(
                    self.output_path
                )

                manifest_df = pd.concat(
                    [existing_df, manifest_df],
                    ignore_index=True,
                )

            manifest_df.to_parquet(
                self.output_path,
                index=False,
            )

            return ManifestResult(
                success=True,
                records_written=len(manifest_rows),
                output_path=str(self.output_path),
            )

        except Exception as ex:

            return ManifestResult(
                success=False,
                records_written=0,
                output_path=str(self.output_path),
                error=str(ex),
            )
from datetime import datetime
from uuid import uuid4

import pandas as pd

from src.ingestion.models import MetadataResult


class MetadataEnricher:

    @staticmethod
    def enrich(
        ticker: str,
        dataframe: pd.DataFrame,
        load_type: str,
    ) -> MetadataResult:

        try:

            df = dataframe.copy()

            pipeline_run_id = str(uuid4())

            ingestion_timestamp = datetime.utcnow()

            df["ingestion_timestamp"] = ingestion_timestamp
            df["pipeline_run_id"] = pipeline_run_id
            df["load_type"] = load_type
            df["source_system"] = "Yahoo Finance"
            df["pipeline_version"] = "1.0.0"

            return MetadataResult(
                ticker=ticker,
                success=True,
                dataframe=df,
                metadata_columns=[
                    "ingestion_timestamp",
                    "pipeline_run_id",
                    "load_type",
                    "source_system",
                    "pipeline_version",
                ],
            )

        except Exception as ex:

            return MetadataResult(
                ticker=ticker,
                success=False,
                dataframe=None,
                metadata_columns=[],
                error=str(ex),
            )
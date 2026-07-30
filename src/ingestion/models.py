from datetime import datetime
from dataclasses import dataclass
import pandas as pd


@dataclass
class DownloadResult:
    ticker: str
    success: bool
    records: int
    dataframe: pd.DataFrame | None
    started_at: datetime
    completed_at: datetime
    duration_seconds: float
    error: str | None = None

@dataclass
class ValidationResult:
    ticker: str
    success: bool
    records_before: int
    records_after: int
    warnings: list[str]
    errors: list[str]
    dataframe: pd.DataFrame | None

@dataclass
class MetadataResult:
    ticker: str
    success: bool
    dataframe: pd.DataFrame | None
    metadata_columns: list[str]
    error: str | None = None

from dataclasses import dataclass


@dataclass
class WriteResult:
    #ticker: str
    success: bool
    records_written: int
    output_path: str
    error: str | None = None

@dataclass
class ManifestResult:
    success: bool
    records_written: int
    output_path: str
    error: str | None = None
from datetime import date

from src.ingestion.runner import IngestionRunner
from src.ingestion.metadata import MetadataEnricher

runner = IngestionRunner()

results = runner.download_historical(
    start_date="2024-04-01",
    end_date=str(date.today()),
)

first = next(result for result in results if result.success)

metadata_result = MetadataEnricher.enrich(
    ticker=first.ticker,
    dataframe=first.dataframe,
    load_type="historical",
)

print(metadata_result.dataframe.head())
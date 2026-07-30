from datetime import date

from src.ingestion.runner import IngestionRunner
from src.ingestion.validator import DataValidator
from src.ingestion.metadata import MetadataEnricher
from src.ingestion.writer import BronzeWriter


runner = IngestionRunner()

download_results = runner.download_historical(
    start_date="2024-04-01",
    end_date=str(date.today()),
)

metadata_results = []

for download_result in download_results:

    if not download_result.success:
        print(f"Skipping {download_result.ticker}: {download_result.error}")
        continue

    # ---------------------------------------------
    # DEBUG: Print the dataframe columns
    # ---------------------------------------------
    print(f"\nTicker: {download_result.ticker}")
    print(download_result.dataframe.columns)
    print(download_result.dataframe.columns.tolist())
    print("-" * 80)

    validation_result = DataValidator.validate(
        ticker=download_result.ticker,
        dataframe=download_result.dataframe,
    )

    if not validation_result.success:
        print(f"Validation failed for {download_result.ticker}")
        print(validation_result.errors)
        continue

    metadata_result = MetadataEnricher.enrich(
        ticker=download_result.ticker,
        dataframe=validation_result.dataframe,
        load_type="historical",
    )

    metadata_results.append(metadata_result)

writer = BronzeWriter()

result = writer.write(metadata_results)

print("\nWrite Result")
print(result)
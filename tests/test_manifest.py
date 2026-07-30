from datetime import date

from src.ingestion.runner import IngestionRunner
from src.ingestion.validator import DataValidator
from src.ingestion.manifest import ManifestWriter

runner = IngestionRunner()

download_results = runner.download_historical(
    start_date="2024-04-01",
    end_date=str(date.today()),
)

validation_results = []

for download in download_results:

    if not download.success:
        continue

    validation = DataValidator.validate(
        ticker=download.ticker,
        dataframe=download.dataframe,
    )

    validation_results.append(validation)

manifest_writer = ManifestWriter()

result = manifest_writer.write(
    load_type="historical",
    download_results=download_results,
    validation_results=validation_results,
)

print(result)
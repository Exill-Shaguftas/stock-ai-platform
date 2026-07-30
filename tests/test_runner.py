from datetime import date

from src.ingestion.runner import IngestionRunner


runner = IngestionRunner()

results = runner.download_historical(
    start_date="2024-04-01",
    end_date=str(date.today()),
)

for result in results:

    print("-" * 60)

    print(result.ticker)

    print(result.success)

    print(result.records)

    if result.error:
        print(result.error)
from datetime import date
from pathlib import Path


from src.ingestion.downloader import YahooFinanceDownloader


today = date.today()

df = YahooFinanceDownloader.download_historical(
    ticker="RELIANCE.NS",
    start_date="2024-01-01",
    end_date=str(today),
)

print(df.head())

print(df.shape)

# import yfinance as yf

# df = yf.download(
#     "RELIANCE.NS",
#     period="5d",
#     progress=False
# )

# print(df.tail())


# Save DataFrame to Parquet
# output_path = Path("data/raw/historical")
# output_path.mkdir(parents=True, exist_ok=True)

# df.to_parquet(
#     output_path / "historical_data.parquet",
#     index=False,
#     engine="pyarrow",
# )

# print(f"Parquet file saved at: {'./data/raw/historical_data.parquet'}")
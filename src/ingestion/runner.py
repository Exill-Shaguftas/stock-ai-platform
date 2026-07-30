from datetime import datetime

from src.shared.config import config
from src.ingestion.downloader import YahooFinanceDownloader
from src.ingestion.models import DownloadResult


class IngestionRunner:

    def __init__(self):
        self.downloader = YahooFinanceDownloader()

    def download_historical(
        self,
        start_date: str,
        end_date: str,
    ) -> list[DownloadResult]:

        symbols = (
            config.get_market_index()
            + config.get_stock_list()
        )

        results: list[DownloadResult] = []

        for symbol in symbols:

            started_at = datetime.now()

            try:

                df = self.downloader.download_historical(
                    ticker=symbol,
                    start_date=start_date,
                    end_date=end_date,
                )

                completed_at = datetime.now()

                results.append(
                    DownloadResult(
                        ticker=symbol,
                        success=True,
                        records=len(df),
                        dataframe=df,
                        started_at=started_at,
                        completed_at=completed_at,
                        duration_seconds=(
                            completed_at - started_at
                        ).total_seconds(),
                    )
                )

            except Exception as ex:

                completed_at = datetime.now()

                results.append(
                    DownloadResult(
                        ticker=symbol,
                        success=False,
                        records=0,
                        dataframe=None,
                        started_at=started_at,
                        completed_at=completed_at,
                        duration_seconds=(
                            completed_at - started_at
                        ).total_seconds(),
                        error=str(ex),
                    )
                )

        return results

    def download_incremental(
        self,
        lookback_days: int = 5,
    ) -> list[DownloadResult]:

        symbols = (
            config.get_market_index()
            + config.get_stock_list()
        )

        results: list[DownloadResult] = []

        for symbol in symbols:

            started_at = datetime.now()

            try:

                df = self.downloader.download_incremental(
                    ticker=symbol,
                    lookback_days=lookback_days,
                )

                completed_at = datetime.now()

                results.append(
                    DownloadResult(
                        ticker=symbol,
                        success=True,
                        records=len(df),
                        dataframe=df,
                        started_at=started_at,
                        completed_at=completed_at,
                        duration_seconds=(
                            completed_at - started_at
                        ).total_seconds(),
                    )
                )

            except Exception as ex:

                completed_at = datetime.now()

                results.append(
                    DownloadResult(
                        ticker=symbol,
                        success=False,
                        records=0,
                        dataframe=None,
                        started_at=started_at,
                        completed_at=completed_at,
                        duration_seconds=(
                            completed_at - started_at
                        ).total_seconds(),
                        error=str(ex),
                    )
                )

        return results
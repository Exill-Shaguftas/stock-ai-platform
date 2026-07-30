from pathlib import Path
import yaml


class ConfigManager:
    """
    Central configuration manager.
    Loads all YAML configuration files once and provides
    access throughout the application.
    """

    def __init__(self):

        project_root = Path(__file__).resolve().parents[2]

        config_dir = project_root / "configs"

        self.settings = self._load_yaml(config_dir / "settings.yml")
        self.tickers = self._load_yaml(config_dir / "tickers.yml")

    @staticmethod
    def _load_yaml(path: Path):

        with open(path, "r", encoding="utf-8") as file:
            return yaml.safe_load(file)

    def get_settings(self):
        return self.settings

    def get_tickers(self):
        return self.tickers

    def get_stock_list(self):
        return self.tickers["stocks"]

    def get_market_index(self):
        return self.tickers["market_index"]

# Shared configuration instance
config = ConfigManager()
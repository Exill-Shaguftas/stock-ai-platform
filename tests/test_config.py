# from src.shared.config import ConfigManager


# config = ConfigManager()

# print(config.get_settings())

# print()

# print(config.get_stock_list())

# print()

# print(config.get_market_index())

from src.shared.config import config

print(config.get_stock_list())
print(config.get_market_index())
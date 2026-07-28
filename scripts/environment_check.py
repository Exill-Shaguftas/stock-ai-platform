import sys

import numpy
import pandas
import yfinance
import sklearn
import snowflake.connector
import openai


def main():
    print("Python:", sys.version)
    print("NumPy:", numpy.__version__)
    print("Pandas:", pandas.__version__)
    print("yfinance:", yfinance.__version__)
    print("scikit-learn:", sklearn.__version__)
    #print("Snowflake connector: imported successfully")
    print("OpenAI SDK: imported successfully")
    print("Environment check passed.")


if __name__ == "__main__":
    main()
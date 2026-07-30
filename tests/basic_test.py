import yfinance as yf

ticker = yf.Ticker("TATAMOTORS.NS")
print(ticker.history(period="5d"))
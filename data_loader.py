import yfinance as yf

spy = yf.download(
    "SPY",
    start="2005-01-01",
    auto_adjust=True
)

vix = yf.download(
    "^VIX", 
    start="2005-01-01"
    )
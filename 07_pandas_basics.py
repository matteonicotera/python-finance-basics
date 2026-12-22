import numpy as np
import pandas as pd
import yfinance as yf

TICKERS = ["LLY", "TSM", "SU.PA"]
NAMES = {"LLY": "Eli Lilly", "TSM": "TSMC", "SU.PA": "Schneider Electric"}
START = "2024-11-01"
END = "2026-11-01"  

# Download daily closing prices and keep only days where all 3 markets traded
prices = yf.download(TICKERS, start=START, end=END, auto_adjust=True)["Close"]
prices = prices.dropna()
prices.to_csv("prices.csv")

# Daily returns, then annualised with 252 trading days
returns = prices.pct_change().dropna()
years = (prices.index[-1] - prices.index[0]).days / 365.25

summary = pd.DataFrame({
    "Last price": prices.iloc[-1],
    "Arithmetic return": returns.mean() * 252,
    "Geometric return": (prices.iloc[-1] / prices.iloc[0]) ** (1 / years) - 1,
    "Annual volatility": returns.std() * np.sqrt(252),})
summary = summary.rename(index=NAMES)  # columns come back sorted, so we use names, not positions

print(f"Trading days kept: {len(prices)}")
print(summary.round(3))
print()
print("Most volatile asset:", summary["Annual volatility"].idxmax())
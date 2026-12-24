import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

NAMES = {"LLY": "Eli Lilly", "TSM": "TSMC", "SU.PA": "Schneider Electric"}
TRADING_DAYS = 252       
CALENDAR_DAYS = 365.25   

# Read the prices saved by 07 
prices = pd.read_csv("prices.csv", index_col=0, parse_dates=True)
prices = prices.rename(columns=NAMES)

returns = prices.pct_change().dropna()
years = (prices.index[-1] - prices.index[0]).days / CALENDAR_DAYS
geometric_return = (prices.iloc[-1] / prices.iloc[0]) ** (1 / years) - 1
volatility = returns.std() * np.sqrt(TRADING_DAYS)

# Rebase every price to 100 on the first day, so the 3 stocks start at the same point
rebased = prices / prices.iloc[0] * 100

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))

# Left chart: growth of 100 invested
for name in rebased.columns:
    ax1.plot(rebased.index, rebased[name], label=name)
ax1.set_title("Growth of 100 invested (Nov 2024 - Oct 2026)")
ax1.set_ylabel("Value (start = 100)")
ax1.legend()

# Right chart: risk vs return, one point per stock
for name in prices.columns:
    ax2.scatter(volatility[name] * 100, geometric_return[name] * 100, s=100)
    ax2.annotate(name, (volatility[name] * 100, geometric_return[name] * 100),
                textcoords="offset points", xytext=(8, 5))
ax2.margins(0.15)  # leave room so the labels are not cut
ax2.set_title("Risk vs return (annualised)")
ax2.set_xlabel("Volatility (%)")
ax2.set_ylabel("Geometric return (%)")

plt.tight_layout()
plt.savefig("08_prices_risk_return.png", dpi=150)
plt.show()
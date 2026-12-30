import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

TRADING_DAYS = 252
N_PATHS = 10000

# Annual return and volatility of Eli Lilly, from the prices saved by 07
prices = pd.read_csv("prices.csv", index_col=0, parse_dates=True)["LLY"]
returns = prices.pct_change().dropna()
mu = returns.mean() * TRADING_DAYS
sigma = returns.std() * np.sqrt(TRADING_DAYS)
start_price = prices.iloc[-1]
dt = 1 / TRADING_DAYS

# Geometric Brownian motion over one year: one row per day, one column per path
rng = np.random.default_rng(1)
shocks = rng.normal(size=(TRADING_DAYS, N_PATHS))
log_returns = (mu - 0.5 * sigma**2) * dt + sigma * np.sqrt(dt) * shocks
paths = start_price * np.exp(log_returns.cumsum(axis=0))
final_prices = paths[-1]

print(f"mu {mu:.1%} | sigma {sigma:.1%} | start price {start_price:.2f}")
print(f"Average final price: {final_prices.mean():.0f} (theory: {start_price * np.exp(mu):.0f})")
print(f"Median final price: {np.median(final_prices):.0f}")
print(f"90% of the final prices are between {np.percentile(final_prices, 5):.0f} and {np.percentile(final_prices, 95):.0f}")
print(f"Paths that end below the start price: {(final_prices < start_price).mean():.1%}")

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))

# Left chart: 50 paths, the median and the range that contains 90% of the paths
days = range(1, TRADING_DAYS + 1)
ax1.plot(days, paths[:, :50], color="lightblue", linewidth=0.8)
ax1.plot(days, np.median(paths, axis=1), color="red", label="Median")
ax1.plot(days, np.percentile(paths, 5, axis=1), color="black", linestyle="--", label="5% and 95%")
ax1.plot(days, np.percentile(paths, 95, axis=1), color="black", linestyle="--")
ax1.set_title("Eli Lilly: 50 simulated paths over one year")
ax1.set_xlabel("Trading days")
ax1.set_ylabel("Price ($)")
ax1.legend()

# Right chart: where the 10,000 paths end
ax2.hist(final_prices, bins=80, color="lightblue", edgecolor="black")
ax2.axvline(start_price, color="black", linestyle="--", label="Start price")
ax2.axvline(np.median(final_prices), color="red", label="Median")
ax2.axvline(final_prices.mean(), color="orange", label="Average")
ax2.set_title("Final prices of the 10,000 paths")
ax2.set_xlabel("Price after one year ($)")
ax2.set_ylabel("Number of paths")
ax2.legend()

plt.tight_layout()
plt.savefig("10_brownian_motion.png", dpi=150)
plt.show()
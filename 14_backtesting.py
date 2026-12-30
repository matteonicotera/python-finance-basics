import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

TRADING_DAYS = 252
RISK_FREE_RATE = 0.04
SHORT_WINDOW = 20
LONG_WINDOW = 50
COST = 0.001        # 0.1% each time I buy or sell

# Prices of Eli Lilly saved by 07, daily returns and the two moving averages
prices = pd.read_csv("prices.csv", index_col=0, parse_dates=True)["LLY"]
returns = prices.pct_change()
short_average = prices.rolling(SHORT_WINDOW).mean()
long_average = prices.rolling(LONG_WINDOW).mean()

# 1 = I hold the stock, 0 = I stay in cash. The signal of one day is used the next day
signal = (short_average > long_average).astype(int)
position = signal.shift(1)
trades = position.diff().abs()
strategy_returns = position * returns - COST * trades

# Start when the two averages are known, so the two investments cover the same days
position = position.iloc[LONG_WINDOW:]
trades = trades.iloc[LONG_WINDOW:]
returns = returns.iloc[LONG_WINDOW:]
strategy_returns = strategy_returns.iloc[LONG_WINDOW:]


def performance(daily_returns):
    """Total return, annual volatility and Sharpe ratio."""
    total_return = (1 + daily_returns).prod() - 1
    volatility = daily_returns.std() * np.sqrt(TRADING_DAYS)
    sharpe = (daily_returns.mean() * TRADING_DAYS - RISK_FREE_RATE) / volatility
    return total_return, volatility, sharpe


print(f"{len(returns)} days, from {returns.index[0].date()} to {returns.index[-1].date()}")
for name, daily_returns in {"Strategy": strategy_returns, "Buy and hold": returns}.items():
    total_return, volatility, sharpe = performance(daily_returns)
    print(f"{name}: return {total_return:.1%} | volatility {volatility:.1%} | Sharpe {sharpe:.2f}")

missed_return = (1 + returns[position == 0]).prod() - 1
print(f"Trades: {trades.sum():.0f} | days with the stock: {position.mean():.1%}")
print(f"Return of the stock on the days in cash: {missed_return:.1%}")

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 9), sharex=True)

# Top chart: the price, the two averages and the days when I hold the stock
ax1.plot(prices, color="blue", alpha=0.6, label="Eli Lilly")
ax1.plot(short_average, color="orange", label="20-day average")
ax1.plot(long_average, color="red", label="50-day average")
ax1.fill_between(position.index, prices.min(), prices.max(), where=position == 1, color="green", alpha=0.12, label="Days with the stock")
ax1.set_title("Eli Lilly: price and moving averages")
ax1.set_ylabel("Price ($)")
ax1.legend()

# Bottom chart: value of 1 dollar invested in each one
ax2.plot((1 + strategy_returns).cumprod(), color="orange", label="Strategy")
ax2.plot((1 + returns).cumprod(), color="blue", label="Buy and hold")
ax2.axhline(1, color="black", linestyle="--", linewidth=0.8)
ax2.set_title("Value of 1 dollar invested")
ax2.set_ylabel("Value ($)")
ax2.legend()

plt.tight_layout()
plt.savefig("14_backtesting.png", dpi=150)
plt.show()

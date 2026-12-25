import numpy as np
import matplotlib.pyplot as plt
import yfinance as yf
from arch import arch_model

TICKER = "LLY"
START = "2016-11-01"
END = "2026-11-01"
TRADING_DAYS = 252
HORIZON = 10

# Daily returns in percent
prices = yf.download(TICKER, start=START, end=END, auto_adjust=True)["Close"].squeeze()
returns = prices.pct_change().dropna() * 100

# GARCH(1,1): variance today = omega + alpha * (yesterday's shock)^2 + beta * yesterday's variance
result = arch_model(returns, vol="GARCH", p=1, q=1).fit(disp="off")
omega = result.params["omega"]
alpha = result.params["alpha[1]"]
beta = result.params["beta[1]"]

# Level the volatility returns to, and number of days to close half of the gap
persistence = alpha + beta
long_run_vol = np.sqrt(omega / (1 - persistence))
half_life = np.log(0.5) / np.log(persistence)

# Volatility estimated for each past day, then forecast for the next days
conditional_vol = result.conditional_volatility
forecast_vol = np.sqrt(result.forecast(horizon=HORIZON).variance.iloc[-1])

print(f"Daily returns: {len(returns)}")
print(f"omega {omega:.4f} | alpha {alpha:.4f} | beta {beta:.4f}")
print(f"p-values: alpha {result.pvalues['alpha[1]']:.3f} | beta {result.pvalues['beta[1]']:.3f}")
print(f"Persistence: {persistence:.3f} | half-life: {half_life:.1f} days")
print(f"Long-run volatility: {long_run_vol:.2f}% a day, {long_run_vol * np.sqrt(TRADING_DAYS):.1f}% a year")
print(f"Highest volatility: {conditional_vol.max():.2f}% on {conditional_vol.idxmax().date()}")
print(f"Forecast: day 1 {forecast_vol.iloc[0]:.2f}% | day {HORIZON} {forecast_vol.iloc[-1]:.2f}%")

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))

# Left chart: volatility of each day
ax1.plot(conditional_vol, color="orange", label="GARCH volatility")
ax1.axhline(long_run_vol, color="red", linestyle="--", label=f"Long run: {long_run_vol:.2f}%")
ax1.set_title("Eli Lilly: daily volatility (GARCH)")
ax1.set_ylabel("Daily volatility (%)")
ax1.legend()

# Right chart: forecast for the next days
ax2.plot(range(1, HORIZON + 1), forecast_vol, color="orange", marker="o", label="Forecast")
ax2.axhline(long_run_vol, color="red", linestyle="--", label=f"Long run: {long_run_vol:.2f}%")
ax2.set_title(f"Forecast for the next {HORIZON} trading days")
ax2.set_xlabel("Days ahead")
ax2.set_ylabel("Daily volatility (%)")
ax2.legend()

plt.tight_layout()
plt.savefig("15_garch.png", dpi=150)
plt.show()
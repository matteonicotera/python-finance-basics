import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import norm

TRADING_DAYS = 252
RISK_FREE_RATE = 0.04
STRIKE = 1500
MATURITY = 1        # in years
N_SIMULATIONS = 100000

# Last price and annual volatility of Eli Lilly, from the prices saved by 07
prices = pd.read_csv("prices.csv", index_col=0, parse_dates=True)["LLY"]
spot = prices.iloc[-1]
sigma = prices.pct_change().dropna().std() * np.sqrt(TRADING_DAYS)


def black_scholes(S, K, T, r, sigma):
    """Price of a European call and of a European put."""
    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)
    call = S * norm.cdf(d1) - K * np.exp(-r * T) * norm.cdf(d2)
    put = K * np.exp(-r * T) * norm.cdf(-d2) - S * norm.cdf(-d1)
    return call, put


def call_greeks(S, K, T, r, sigma):
    """How the call price reacts to the stock price, the volatility and time."""
    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)
    delta = norm.cdf(d1)
    gamma = norm.pdf(d1) / (S * sigma * np.sqrt(T))
    vega = S * norm.pdf(d1) * np.sqrt(T) / 100      # for 1 point of volatility
    time_decay = -S * norm.pdf(d1) * sigma / (2 * np.sqrt(T))
    interest = -r * K * np.exp(-r * T) * norm.cdf(d2)
    theta = (time_decay + interest) / 365      # for 1 day
    return delta, gamma, vega, theta


call, put = black_scholes(spot, STRIKE, MATURITY, RISK_FREE_RATE, sigma)
delta, gamma, vega, theta = call_greeks(spot, STRIKE, MATURITY, RISK_FREE_RATE, sigma)

# Check with a simulation: same model as in 10, with the risk-free rate instead of mu
rng = np.random.default_rng(1)
shocks = rng.normal(size=N_SIMULATIONS)
final_prices = spot * np.exp((RISK_FREE_RATE - 0.5 * sigma**2) * MATURITY + sigma * np.sqrt(MATURITY) * shocks)
simulated_call = np.exp(-RISK_FREE_RATE * MATURITY) * np.maximum(final_prices - STRIKE, 0).mean()

print(f"Stock price {spot:.2f} | strike {STRIKE} | volatility {sigma:.1%}")
print(f"Call {call:.2f} | put {put:.2f}")
print(f"Call with {N_SIMULATIONS:,} simulations: {simulated_call:.2f}")
print(f"Delta {delta:.3f} | gamma {gamma:.5f} | vega {vega:.2f} | theta {theta:.2f}")

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))

# Left chart: value of the call today and at maturity, for different stock prices
stock_prices = np.linspace(700, 2300, 200)
ax1.plot(stock_prices, black_scholes(stock_prices, STRIKE, MATURITY, RISK_FREE_RATE, sigma)[0], color="blue", label="Call today")
ax1.plot(stock_prices, np.maximum(stock_prices - STRIKE, 0), color="black", linestyle="--", label="Call at maturity")
ax1.axvline(spot, color="gray", linestyle=":", label="Current stock price")
ax1.set_title("Value of the call and price of the stock")
ax1.set_xlabel("Stock price ($)")
ax1.set_ylabel("Value of the call ($)")
ax1.legend()

# Right chart: price of the call and of the put for different volatilities
volatilities = np.linspace(0.05, 0.80, 200)
calls, puts = black_scholes(spot, STRIKE, MATURITY, RISK_FREE_RATE, volatilities)
ax2.plot(volatilities * 100, calls, color="blue", label="Call")
ax2.plot(volatilities * 100, puts, color="red", label="Put")
ax2.axvline(sigma * 100, color="gray", linestyle=":", label="Eli Lilly's volatility")
ax2.set_title("Price of the options and volatility")
ax2.set_xlabel("Annual volatility (%)")
ax2.set_ylabel("Price of the option ($)")
ax2.legend()

plt.tight_layout()
plt.savefig("11_black_scholes.png", dpi=150)
plt.show()
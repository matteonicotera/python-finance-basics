import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.optimize import minimize

NAMES = {"LLY": "Eli Lilly", "TSM": "TSMC", "SU.PA": "Schneider Electric"}
TRADING_DAYS = 252
RISK_FREE_RATE = 0.04  # close to the average US 3-month rate over the period (3.9%)
N_PORTFOLIOS = 10000

# Read the prices saved by 07, then annualize the average returns and the covariances
prices = pd.read_csv("prices.csv", index_col=0, parse_dates=True).rename(columns=NAMES)
returns = prices.pct_change().dropna()
mean_returns = returns.mean() * TRADING_DAYS
cov_matrix = returns.cov() * TRADING_DAYS
n_assets = len(prices.columns)


def portfolio_return(weights):
    return weights @ mean_returns


def portfolio_volatility(weights):
    return np.sqrt(weights @ cov_matrix @ weights)


def negative_sharpe(weights):
    return -(portfolio_return(weights) - RISK_FREE_RATE) / portfolio_volatility(weights)


def find_best_weights(function):
    # Weights between 0 and 1 (no short selling) that sum to 1 and minimize the function
    start = np.ones(n_assets) / n_assets
    bounds = [(0, 1)] * n_assets
    constraint = {"type": "eq", "fun": lambda weights: weights.sum() - 1}
    return minimize(function, start, bounds=bounds, constraints=constraint).x


# Random portfolios: each row is one portfolio, and its weights sum to 1
rng = np.random.default_rng(42)
random_weights = rng.random((N_PORTFOLIOS, n_assets))
random_weights = random_weights / random_weights.sum(axis=1, keepdims=True)
random_returns = np.array([portfolio_return(weights) for weights in random_weights])
random_volatilities = np.array([portfolio_volatility(weights) for weights in random_weights])
random_sharpes = (random_returns - RISK_FREE_RATE) / random_volatilities

# Exact portfolios
portfolios = {
    "Maximum Sharpe": find_best_weights(negative_sharpe),
    "Minimum volatility": find_best_weights(portfolio_volatility),}

print("Correlations:")
print(returns.corr().round(2))
print(f"\nBest Sharpe among the random portfolios: {random_sharpes.max():.2f}")

plt.figure(figsize=(10, 6))
plt.scatter(random_volatilities * 100, random_returns * 100, c=random_sharpes, cmap="viridis", s=8)
plt.colorbar(label="Sharpe ratio")

for (title, weights), color in zip(portfolios.items(), ["red", "blue"]):
    ret, vol = portfolio_return(weights), portfolio_volatility(weights)
    print(f"\n{title}: return {ret:.1%} | volatility {vol:.1%} | Sharpe {-negative_sharpe(weights):.2f}")
    print(pd.Series(weights * 100, index=prices.columns).round(1))
    plt.scatter(vol * 100, ret * 100, color=color, marker="*", s=300, label=title)

plt.title("Random portfolios and the two optimal ones")
plt.xlabel("Volatility (%)")
plt.ylabel("Expected return (%)")
plt.legend()
plt.savefig("12_markowitz.png", dpi=150)
plt.show()
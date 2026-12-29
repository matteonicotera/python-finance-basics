import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats

# Daily returns of Eli Lilly in percent, from the prices saved by 07
prices = pd.read_csv("prices.csv", index_col=0, parse_dates=True)
returns = prices["LLY"].pct_change().dropna() * 100
mean = returns.mean()
std = returns.std()

# Share of days further than 1, 2 and 3 standard deviations from the mean
distance = (returns - mean).abs() / std

print(f"Days: {len(returns)} | mean {mean:.3f}% | standard deviation {std:.2f}%")
for k in [1, 2, 3]:
    real = (distance > k).mean()
    normal = 2 * stats.norm.sf(k)
    print(f"Beyond {k} std: real {real:.1%} | normal {normal:.1%}")

# Shape of the distribution (both are 0 for a normal distribution) and normality test
print(f"Skewness: {stats.skew(returns):.2f} | excess kurtosis: {stats.kurtosis(returns):.2f}")
print(f"Jarque-Bera p-value: {stats.jarque_bera(returns).pvalue:.3f}")
print(f"Worst day: {returns.min():.1f}% on {returns.idxmin().date()}, {distance[returns.idxmin()]:.1f} std from the mean")

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))

# Left chart: histogram of the real returns and normal curve with the same mean and std
x = np.linspace(returns.min(), returns.max(), 300)
ax1.hist(returns, bins=50, density=True, color="lightblue", edgecolor="black", label="Real returns")
ax1.plot(x, stats.norm.pdf(x, mean, std), color="red", label="Normal distribution")
ax1.set_title("Eli Lilly: real returns vs normal distribution")
ax1.set_xlabel("Daily return (%)")
ax1.set_ylabel("Density")
ax1.legend()

# Right chart: Q-Q plot, the points follow the line if the returns are normal
stats.probplot(returns, plot=ax2)
ax2.set_title("Q-Q plot")
ax2.set_xlabel("Quantiles of the normal distribution")
ax2.set_ylabel("Real returns (%)")

plt.tight_layout()
plt.savefig("09_distributions.png", dpi=150)
plt.show()
import numpy as np

# Store the returns in a numpy array so we can compute without loops
returns = np.array([0.10, -0.04, 0.06, 0.02, -0.01, 0.07])

print(f"Average return: {np.mean(returns)*100:.2f}%")
# ddof=1 divides by n-1 (sample), same as our 05
print(f"Volatility:     {np.std(returns, ddof=1)*100:.2f}%")
print(f"Max return:     {np.max(returns)*100:.2f}%")
print(f"Min return:     {np.min(returns)*100:.2f}%")

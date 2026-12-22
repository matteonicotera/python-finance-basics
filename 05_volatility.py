def calculate_average_return(returns):
    return sum(returns) / len(returns)

def calculate_volatility(returns):
    average = calculate_average_return(returns)
    squared_differences = [(r - average) ** 2 for r in returns]
    variance = sum(squared_differences) / (len(returns) - 1)
    return variance ** 0.5

assets = {
    "Asset A": [0.10, -0.04, 0.06, 0.02, -0.01, 0.07],
    "Asset B": [0.02, 0.03, 0.01, -0.02, 0.04, 0.05],
    "Asset C": [0.05, 0.04, 0.03, 0.06, -0.02, 0.01],}

for name, returns in assets.items():
    average = calculate_average_return(returns)
    volatility = calculate_volatility(returns)
    print(f"{name}: average {average*100:.2f}% | volatility {volatility*100:.2f}%")

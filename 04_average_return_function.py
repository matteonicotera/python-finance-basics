def calculate_average_return(returns):
    sum_of_returns = sum(returns)
    number_of_returns = len(returns)
    average_return = sum_of_returns / number_of_returns
    return average_return
def calculate_geometric_return(returns):
    growth = 1
    for r in returns:
        growth = growth * (1 + r)
    geometric_return = growth ** (1 / len(returns)) - 1
    return geometric_return

assets = {
    "Asset A": [0.10, -0.04, 0.06, 0.02, -0.01, 0.07],
    "Asset B": [0.02, 0.03, 0.01, -0.02, 0.04, 0.05],
    "Asset C": [0.05, 0.04, 0.03, 0.06, -0.02, 0.01],}

for name, returns in assets.items():
    arithmetic = calculate_average_return(returns)
    geometric = calculate_geometric_return(returns)
    print(f"{name}: arithmetic {arithmetic*100:.2f}% | geometric {geometric*100:.2f}%")


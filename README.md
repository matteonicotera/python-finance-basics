# Python finance projects

I'm Matteo Nicotera, a third-year Economics and Finance student at Université Catholique de Lille. In this repository, I use Python to apply what I study in finance.

It contains 15 small projects, from compound interest to a GARCH model. For each one, I explain the question, what I found and what the result can't tell. The most complete ones are the portfolio (12), the VaR (13), the trading strategy (14) and the GARCH model (15).

Most projects use the same three stocks: Eli Lilly, TSMC and Schneider Electric, from November 2024 to October 2026. File 07 downloads the prices and saves them in `prices.csv`, so the next files work with the same data.

## The basics (01 to 06)

I started with compound interest, average returns and volatility on small made-up examples. The most useful thing I learned is the difference between the arithmetic and the geometric average. If I lose 50% and then gain 50%, the average return is 0%, but I have really lost 25% of my money.

The numbers are invented and there are no fees or inflation, so these files only show how the calculations work.

Code: from [01_compound_returns.py](01_compound_returns.py) to [06_numpy_basics.py](06_numpy_basics.py)

## Three real stocks (07 and 08)

TSMC had the best return, about 47% a year, and Eli Lilly made about 33%. Schneider made only 1% a year with a volatility of 36%, almost as much as the others. So taking more risk is not always rewarded.

This depends a lot on the two years I chose. Schneider is also in euros and the two others in dollars, and I didn't convert the prices.

Code: [07_pandas_basics.py](07_pandas_basics.py) and [08_matplotlib_basics.py](08_matplotlib_basics.py)

![Prices, risk and return of the three stocks](08_prices_risk_return.png)

## Are returns normal? (09)

Many models assume that returns follow a normal distribution, so I checked it on Eli Lilly. It doesn't work well for the extreme days: 7 days were more than three standard deviations away from the average, and a normal distribution would give about 1. A model based on it underestimates the very big losses.

With one stock over two years, a few extreme days weigh a lot in this result. It also doesn't tell me which distribution to use instead.

Code: [09_distributions.py](09_distributions.py)

![Returns of Eli Lilly compared with a normal distribution](09_distributions.png)

## Simulating future prices (10)

I simulate 10,000 possible paths for the price of Eli Lilly over one year, with a geometric Brownian motion. The price starts at 1,416 dollars, and 90% of the paths end between 1,020 and 3,544. What I keep from it is how uncertain a stock price is after only one year.

I don't see this as a forecast, because the trend comes from two very good years. The model also uses normal shocks, so it probably shows fewer crashes than there are in reality.

Code: [10_brownian_motion.py](10_brownian_motion.py)

![Simulated prices of Eli Lilly](10_brownian_motion.png)

## The price of an option (11)

I use the Black-Scholes formula to price a one-year option on Eli Lilly with a strike of 1,500 dollars. The call is worth about 203 dollars and the put about 228. I also priced the call with 100,000 simulations and found 201, which is close. Both options get more expensive when the volatility goes up, because a big move can bring a large gain while the buyer can't lose more than the price of the option.

The formula needs a constant volatility, and I used the one of the past two years. Traders use what they expect for the future, so the market price can be different.

Code: [11_black_scholes.py](11_black_scholes.py)

![Black-Scholes prices](11_black_scholes.png)

## Choosing a portfolio (12)

I look for the best way to split money between the three stocks, following Markowitz. By mixing them, the volatility can go down to 24%, while the least risky stock alone is at 36%. This is the effect of diversification. The portfolio with the best Sharpe ratio is 46% Eli Lilly and 54% TSMC.

I would not invest with these weights. They are the best ones for the past, and they change a lot when I use only the first or the second year.

Code: [12_markowitz_portfolio.py](12_markowitz_portfolio.py), with more detail in [the notebook](markowitz_portfolio_optimization.ipynb)

![Random portfolios and the two optimal ones](12_markowitz.png)

## Losses on a bad day (13)

With 100,000 dollars invested in Eli Lilly, the one-day VaR at 95% is about 3,270 dollars. It means that the loss was bigger than this on about 1 day out of 20. On those days, the average loss was about 5,270 dollars, which is the CVaR. With a normal distribution, the VaR is higher (3,830) but the CVaR is lower (4,840). So what the normal distribution misses is how bad the worst days are.

I checked the VaR on the same days I used to calculate it, so this is not a real test. It also can't show a loss bigger than the worst one of these two years.

Code: [13_var_cvar.py](13_var_cvar.py)

![VaR and CVaR of Eli Lilly](13_var_cvar.png)

## Testing a trading strategy (14)

I hold Eli Lilly when its 20-day average price is above its 50-day average, and I stay in cash the rest of the time. The strategy made 32%, but just keeping the stock made 89%. The averages react late, and the stock gained 42% on the days when I was in cash. The strategy was less volatile, but not enough to make up for it: its Sharpe ratio is 0.56 against 1.03.

This doesn't prove that the rule never works. I tested it on one stock, over less than two years and with only 9 trades.

Code: [14_backtesting.py](14_backtesting.py), with more detail in [the notebook](backtesting_moving_average.ipynb)

![Moving average strategy on Eli Lilly](14_backtesting.png)

## A volatility that changes (15)

In the other projects, the volatility is the same every day. Here I use a GARCH model on ten years of Eli Lilly prices to estimate it day by day. It is around 2% a day in the long run, but it went up to 5.4% in March 2020 with Covid. After a shock it comes back slowly: it takes about 11 trading days to close half of the gap.

The model assumes that the shocks are normal, but the very large moves of Eli Lilly are more frequent than that. I also haven't tested its forecasts on new days yet.

Code: [15_garch.py](15_garch.py), with more detail in [the notebook](garch_volatility.ipynb)

![Volatility of Eli Lilly with a GARCH model](15_garch.png)

## Running the code

I use Python 3.9. The libraries are installed with:

```
pip install numpy pandas matplotlib scipy yfinance arch
```

Then each file runs on its own, for example `python3 11_black_scholes.py`.

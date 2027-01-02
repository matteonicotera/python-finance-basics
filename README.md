# Python finance projects

I'm Matteo Nicotera, a third-year Economics and Finance student at Université Catholique de Lille. I use this repository to learn Python by applying it to finance. The first files are very simple, and each project reuses something from the ones before.

Most projects use the same three stocks: Eli Lilly, TSMC and Schneider Electric, from November 2024 to October 2026. File 07 downloads the prices and saves them in `prices.csv`, so the next files work with the same data.

## The basics (01 to 06)

I started with compound interest, average returns and volatility on small made-up examples. The most useful thing I learned here is the difference between the arithmetic and the geometric average. If I lose 50% and then gain 50%, the average return is 0%, but I have really lost 25% of my money.

## Three real stocks (07 and 08)

Here I calculate the return and the risk of the three stocks. TSMC had the best return, about 47% a year, and Eli Lilly made about 33%. Schneider made only 1% a year with a volatility of 36%, almost as much as the others. So taking more risk is not always rewarded, at least over two years.

![Prices, risk and return of the three stocks](08_prices_risk_return.png)

## Are returns normal? (09)

Many models assume that returns follow a normal distribution, so I wanted to check it on Eli Lilly. It doesn't work well for the extreme days. Over the period, 7 days were more than three standard deviations away from the average, and a normal distribution would give about 1. A model based on it underestimates the big losses.

![Returns of Eli Lilly compared with a normal distribution](09_distributions.png)

## Simulating future prices (10)

I simulate 10,000 possible paths for the price of Eli Lilly over one year, with a geometric Brownian motion. The price starts at 1,416 dollars, and 90% of the paths end between 1,020 and 3,544. I don't see this as a forecast, because the trend comes from two very good years. What I keep from it is how uncertain a stock price is after only one year.

![Simulated prices of Eli Lilly](10_brownian_motion.png)

## The price of an option (11)

I use the Black-Scholes formula to price a one-year option on Eli Lilly with a strike of 1,500 dollars. The call is worth about 203 dollars and the put about 228. To check the formula, I also priced the call with 100,000 simulations and found 201. The second chart shows that both options get more expensive when the volatility goes up. The formula needs one constant volatility, which is its main weakness.

![Black-Scholes prices](11_black_scholes.png)

## Choosing a portfolio (12)

I look for the best way to split money between the three stocks, following Markowitz. By mixing them, the volatility can go down to 24%, while the least risky stock alone is at 36%. This is the effect of diversification. The portfolio with the best Sharpe ratio is 46% Eli Lilly and 54% TSMC, but I would not invest with these weights: they change a lot when I use only the first or the second year.

There is more detail in [the notebook](markowitz_portfolio_optimization.ipynb).

![Random portfolios and the two optimal ones](12_markowitz.png)

## Losses on a bad day (13)

With 100,000 dollars invested in Eli Lilly, the one-day VaR at 95% is about 3,270 dollars. It means that the loss was bigger than this on about 1 day out of 20. On those days, the average loss was about 5,270 dollars, which is the CVaR. The gap between the two is larger than with a normal distribution, and this is consistent with project 09: when a day is bad, it can be very bad.

![VaR and CVaR of Eli Lilly](13_var_cvar.png)

## Testing a trading strategy (14)

The rule is simple: I hold Eli Lilly when its 20-day average price is above its 50-day average, and I stay in cash the rest of the time. The strategy made 32%, but just keeping the stock made 89%. The averages react late, and the stock gained 42% on the days when I was in cash. The strategy was less volatile, but its Sharpe ratio is still lower, 0.56 against 1.03. It is only one stock over a short period, so I can't say that the rule never works.

There is more detail in [the notebook](backtesting_moving_average.ipynb).

![Moving average strategy on Eli Lilly](14_backtesting.png)

## A volatility that changes (15)

In the other projects, the volatility is the same every day. Here I use a GARCH model on ten years of Eli Lilly prices to estimate it day by day. It is around 2% a day in the long run, but it went up to 5.4% in March 2020 with Covid. After a shock it comes back slowly: it takes about 11 trading days to close half of the gap. This shows why the constant volatility of Black-Scholes is a strong simplification. The model still has a limit: it assumes that the shocks are normal, but the very large moves of Eli Lilly are more frequent than that.

There is more detail in [the notebook](garch_volatility.ipynb).

![Volatility of Eli Lilly with a GARCH model](15_garch.png)

## Running the code

I use Python 3.9. The libraries are installed with:

```
pip install numpy pandas matplotlib scipy yfinance arch
```

Then each file runs on its own, for example `python3 11_black_scholes.py`.

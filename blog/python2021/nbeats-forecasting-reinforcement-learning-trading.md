# Stock forecasting where the naive baseline wins on error and loses money

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/python2021/nbeats-forecasting-reinforcement-learning-trading

In short: Paweł Skrzypek and Anna Warno (7bulls.com) at Conf42 Python 2021 on ML time series forecasting, N-BEATS and a reinforcement learning trading agent

In stock prediction, the model that predicts tomorrow equals today often posts the best error metrics and is useless for investing. At Conf42 Python 2021, [Paweł Skrzypek](https://www.conf42.com/Python_2021_Pawe_Skrzypek_Anna_Warno_ai_forecasting_methods_investments_portfolio_optimization), CTO, and Anna Warno, data scientist, both of 7bulls.com, surveyed the machine learning methods that overtook classical forecasting in the M4 and M5 competitions, then built a Python pipeline from yfinance data to N-BEATS forecasts to a toy reinforcement learning agent that trades.

Skrzypek gives the map and Warno the hands-on half. The demo is deliberately small, and they say so.

## Why did machine learning take over forecasting?

Until a few years before the talk, Skrzypek says, statistical methods ruled: ARMA and ARIMA, exponential smoothing, ARCH/GARCH, the Theta method. The M competitions, organised by the University of Nicosia and Professor Spyros Makridakis, changed that. M4 ran on 100,000 time series of varying length and frequency, its first and second places went to hybrid methods, and M5 was dominated by machine learning. On finance specifically: "for financial time series we are able to achieve over 60% of the accuracy, which is a very significant number for the financial time series," Paweł Skrzypek said at Conf42 Python 2021. Low for most series, but a real edge in portfolio construction. He mentions a first version of their platform already deployed for an investment fund in Luxembourg.

## Five methods worth knowing

- **ES-RNN hybrid**, the M4 winner by Slawek Smyl of Uber. Its exponential smoothing preprocessing is learned by backpropagation together with the network weights, it has its own way of ensembling and assigning models to series, and it uses residual, dilated LSTMs with attention.
- **N-BEATS**, pure machine learning, built from stacked blocks for trend, seasonality and generic patterns, with explainability, transfer learning and ensembling.
- **Facebook Prophet**, generalised additive models in a library. The easiest to start with, and it gives uncertainty intervals, not just a point.
- **GluonTS**, a full probabilistic forecasting framework with many models and transformations, cloud support and a strong research community. Harder than Prophet, much more powerful.
- **Tsetlin machines**, stochastic learning automata (an idea dating to the 1960s) that learn a probability distribution for each feature. The odd one out, and he treats it as such.

## From yfinance to N-BEATS

Warno's pipeline uses yfinance (Yahoo Finance data, for learning purposes) for daily open, high, low, close and volume, QuantStats for its 20-odd ready-made plots and metrics, and statsmodels for seasonal decomposition, transformations and outlier detection. She thinks statsmodels does a fine job of replacing R for classical analysis. A Kalman filter gets a mention for its smoothing.

The target is the closing price at daily and weekly frequency, which she calls very noisy and very hard to predict. Data splits into train, validation and test. Benchmarks first: naive (repeat the last value), exponential smoothing and ARIMA. Then N-BEATS from PyTorch Forecasting, built on PyTorch Lightning.

The punchline is in the comparison table. "naive method achieves surprisingly good scores. However, from investor point of view, its prediction is worthless," Anna Warno said. A model with good mean absolute error may only be the series shifted by a day, so she adds the metric investors care about: how often the model gets the direction of the move right. The numbers, she stresses, are examples that vary a lot between stocks.

## A reinforcement learning agent, kept honest

The last step treats the market as a game where profit is the score. Instead of an existing environment such as FinRL, she writes a minimal OpenAI Gym environment for one stock. The observation is past prices, shares and cash held, time remaining and the forecasts from the previous step. The reward is cash plus shares at the current price. Actions buy or sell a percentage: sell up to 100% of holdings, buy at most three shares a day. Episodes last 20 days to keep training short. The agent is PPO from Stable Baselines3 with small multilayer perceptrons, evaluated on the last 365 days with 365 different start dates.

Against buy-and-hold and a simple last-n-values rule, over four runs on randomly chosen companies, the agent is not the worst. She is explicit that this proves nothing, since fair comparison is hard, but it suggests the approach has potential.

## Who should watch

Python developers moving into time series, quants curious which ML forecasters are worth trying, and anyone about to report a stock model's MAE without checking the naive baseline. Skip it if you want a production trading system; this is a map and a sandbox.

## Related Conf42 talks

- The same pair on [ensembling techniques for time series forecasting](https://www.conf42.com/Python_2022_Pawel_Skrzypek_Anna_Warno_ensembling_techniques_time_series_forecasting) at Conf42 Python 2022.
- Their [time series forecasting methods](https://www.conf42.com/Machine_Learning_2021_Pawel_Skrzypek_Anna_Warno_Time_Series_Forecasting_Methods) talk at Conf42 Machine Learning 2021.
- Piotr Stepinski on [forecasting time series](https://www.conf42.com/Machine_Learning_2024_Piotr_Stepinski_forecasting_timeseries) at Conf42 Machine Learning 2024.

[Watch the talk on YouTube](https://youtu.be/AiavxedXWJA).

## Watch the talk

[Complex AI Forecasting Methods for Investments Portfolio Optimization](https://www.conf42.com/Python_2021_Pawe_Skrzypek_Anna_Warno_ai_forecasting_methods_investments_portfolio_optimization) at Conf42 Python 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

# Forecasting after M4, and why the naive baseline comes first

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/ml2021/time-series-forecasting-nbeats-tft-ensembles

In short: Pawel Skrzypek and Anna Warno (7bulls.com) at Conf42 Machine Learning 2021 on ES-Hybrid, N-BEATS, TFT and ensembling for time series forecasting

Machine learning took over time series forecasting in 2018, and ensembling is still the cheapest accuracy you can buy. At Conf42 Machine Learning 2021, Pawel Skrzypek, CTO at 7bulls.com, reviews the methods that won the M4 and M5 competitions, and data scientist Anna Warno then forecasts air pollution with N-BEATS and the Temporal Fusion Transformer, ending with an ensemble that beat the best single model by more than 15% on mean absolute error.

Two talks in one: a short literature review, then a practical session with real data, missing values and all.

## What changed with the M4 competition?

For a long time statistical methods dominated forecasting, typically ensembled, and ML trailed. Skrzypek dates the break to 2018 and the M4 results. The M competitions, run by Professor Spyros Makridakis of the University of Nicosia, are the most prestigious benchmark in the field; M4 asked for forecasts on about 100,000 series. First and second place went to hybrid methods mixing statistics and ML, and M5 was dominated by pure ML.

The methods he covers:

- **ES-Hybrid**, Slawek Smyl's M4 winner: Holt-Winters exponential smoothing for preprocessing, feeding an LSTM with dilations and residual connections, ideas borrowed from CNNs for images, and heavy ensembling of the best models per series.
- **N-BEATS**, pure ML, published after M4 and claiming better results on its data. Stacks of blocks with residual links, trend, seasonality and generic block types for some explainability, transfer learning, and ensembles of over 100 models.
- **GluonTS**, a ready framework rather than a method, with transformers among its models, probabilistic forecasting and cloud training. Not easy to use, he says, but easier than compiling research code yourself.
- **The Tsetlin machine**, based on stochastic learning automata. It learns a probability distribution per parameter and updates it after every prediction, so it retrains as it goes, a different approach from gradient descent that is useful as one more voice in an ensemble.

At AI Investments, his team applies these to financial series and reports over 60% accuracy on long test periods.

## Start with missing data, then the naive forecast

Warno picks a public air quality dataset because it is multidimensional, hard and big enough: around 40,000 hourly rows and about 15 columns, six pollutants, six weather variables and date fields. It looks like noise until you aggregate it by week.

Missing data gets serious attention. Bar plots, heatmaps and a dendrogram show which columns lose values together (the weather ones, strongly correlated). Histograms of consecutive gaps show most are short, but runs of 60 exist. Short gaps get interpolated, and she compares forward fill, linear and higher-order splines on artificially removed values. Long gaps are not filled at all: the series is split into two. Then normalisation, sometimes Box-Cox, and hours and days encoded on the unit circle so 23:00 sits next to midnight.

The target is nitrogen dioxide, six hours ahead, evaluated with a rolling window on a train, validation and test split. First come two naive predictors, last value and same hour the previous day, plus classical models such as SARIMA, Prophet, TBATS and exponential smoothing. "So it's a good practice to start first with naive prediction," Anna Warno said at Conf42 Machine Learning 2021, because metrics that look fine at first glance can hide a model worse than repeating yesterday. MASE builds that comparison into the metric.

## N-BEATS or TFT?

They complement each other. N-BEATS is univariate and interpretable through its trend and seasonality blocks. The Temporal Fusion Transformer handles multivariate data with categorical, continuous and static inputs, has a variable selection network, accepts known future inputs for conditional forecasts and explains itself through attention. Training uses early stopping, learning rate scheduling and gradient clipping, with Optuna for search when time allows.

TFT with quantile loss scored the best mean absolute error. The naive baselines sat around 25, so the networks clearly learned something.

## Ensembles of near-identical models

The step Warno calls extremely effective for the effort is ensembling. Models with the same architecture differing only in loss function (quantile, MAE, RMSE and a custom delayed loss) combined for more than 15% MAE improvement over the best single model. Even the worst TFT, the one trained with the delayed loss, contributed positively.

TFT's interpretability closes the talk. The most influential time point was 168 hours back, a seven-day lag that suggests weekly seasonality, and the most important feature was the target, NO2, itself.

## Who should watch

Anyone forecasting with ARIMA and wondering what the neural methods add, and ML engineers who want a disciplined workflow: gap analysis, baselines, rolling evaluation, then ensembles. Note the speakers work on forecasting commercially, so the method picks reflect their own stack.

## Related Conf42 talks

- [Pawel Skrzypek and Anna Warno on ensembling techniques for time series forecasting](https://www.conf42.com/Python_2022_Pawel_Skrzypek_Anna_Warno_ensembling_techniques_time_series_forecasting), the follow-up at Conf42 Python 2022.
- [Nidal Albeiruti on feature engineering for binary IoT sensors](https://www.conf42.com/Machine_Learning_2021_Nidal_Albeiruti_Feature_Engineering_Techniques_Binary_IoT_Sensors), also at Conf42 Machine Learning 2021.
- [Anais Dotis-Georgiou on time series database application architecture](https://www.conf42.com/Python_2023_Anais_DotisGeorgiou_time_series_database_application_architecture) at Conf42 Python 2023.

[Watch Pawel Skrzypek and Anna Warno's talk](https://www.conf42.com/Machine_Learning_2021_Pawel_Skrzypek_Anna_Warno_Time_Series_Forecasting_Methods)

[Watch the talk on YouTube](https://youtu.be/ng8i5KPf6d0).

## Watch the talk

[Advanced machine learning time series forecasting methods review](https://www.conf42.com/Machine_Learning_2021_Pawel_Skrzypek_Anna_Warno_Time_Series_Forecasting_Methods) at Conf42 Machine Learning 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

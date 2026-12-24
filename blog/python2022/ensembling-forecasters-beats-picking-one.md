# Stop picking the best forecaster and let a network blend them

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/python2022/ensembling-forecasters-beats-picking-one

In short: Pawel Skrzypek (Omphalos Fund) and Anna Warno (7bulls.com) at Conf42 Python 2022 on ensembling time series forecasters, up to a neural ensembler

Which forecaster is best? Depends on the week. At Conf42 Python 2022, Pawel Skrzypek, CEO of Omphalos Fund, and Anna Warno of 7bulls.com showed why the winning answer in time series is usually several forecasters combined, and how a small neural network trained as the ensembler beat every simple combination on a real cloud-resource dataset.

Pawel gives the theory in about ten minutes; Anna spends the rest on a production case study.

## Why did ensembling win the M4 competition?

Ensembling simply means combining the outputs of several forecasters to get better accuracy and, just as important, more stable results, because one model having a bad period gets outvoted. The simple forms are voting for classification, averaging for regression, plus stacking and bagging.

Pawel's point is that the breakthroughs in the M4 and M5 competitions, run by forecasting veteran Spyros Makridakis, leaned on cleverer ensembling. The hybrid exponential smoothing model that won M4 rated every model on every series during training with sMAPE, after each epoch, and kept a set of the best models per series for the final prediction. N-BEATS, its successor, ensembles up to 100 models trained on different subsets of the data, different loss functions and different horizons, so no single wrong model can spoil the forecast. For the financial series he works on, he says, ensembling significantly improves both accuracy and robustness.

## The real problem: forecasting cloud usage in real time

Anna's case is a system that forecasts cloud resource usage and decides whether to scale, say, the number of instances. Several forecasters, among them the Temporal Fusion Transformer and N-BEATS, are trained independently and each sends a prediction on the same clock, every 10 seconds for example. The ensembler has to turn those into one number.

Real time makes it messy. Predictions go missing because of delays or a model that is not ready yet, the solution has to work across applications and metrics, and it must survive a forecaster that goes badly wrong.

"Large predictions error can lead to bad decisions and be very costly in cloud computing environment," Anna Warno said at Conf42 Python 2022.

## Simple ensembles: good, but never consistently best

The demo dataset is 6,000 rows of CPU usage predicted by five forecasters on a test set. The simple ensemblers are naive mean, mean over the best subset of forecasters (scored by mean absolute error on a training window), mean over the best n on the last k steps, weights found with linear programming (positive, summing to one), and weights proportional to each model's scores.

Across five metrics, linear programming wins most often, while mean over the best subset tends to win on sMAPE, and which method leads changes from one stretch of the series to the next. Ensembles beat the best single forecaster, but there is no single best ensemble.

## The neural ensembler

So Anna trains one. Each input has a past part, holding every forecaster's errors (real minus predicted), the real values and a time index, and a future part with every forecaster's predictions. She tried fully connected networks and 1D convolutional networks with and without residual connections and attention. The 1D CNN with residual connections came out on top, with attention adding little.

For the missing-prediction problem, a second model is trained with random forecaster columns zeroed out and a mask marking which ones are absent; it keeps returning good results when inputs drop. On the comparison plot the deep learning ensembler is the best method throughout, where the simple ones swap places. Her caveat: it needs a reasonable amount of data before it can be trained, so simple ensembles are the place to start.

## Who should watch

Anyone running more than one forecasting model in production, especially for autoscaling or finance. It assumes you know what TFT and N-BEATS are; it does not show code.

## Related Conf42 talks

- Pawel Skrzypek and Anna Warno on [time series forecasting methods](https://www.conf42.com/Machine_Learning_2021_Pawel_Skrzypek_Anna_Warno_Time_Series_Forecasting_Methods) at Conf42 Machine Learning 2021.
- Piotr Stepinski on [forecasting time series](https://www.conf42.com/Machine_Learning_2024_Piotr_Stepinski_forecasting_timeseries).
- Andrei Stroganov on [ML ensemble performance](https://www.conf42.com/Cloud_Native_2025_Andrei_Stroganov_ml_ensemble_performance).

[Watch Pawel Skrzypek and Anna Warno's talk](https://www.conf42.com/Python_2022_Pawel_Skrzypek_Anna_Warno_ensembling_techniques_time_series_forecasting)

[Watch the talk on YouTube](https://youtu.be/qDqNyfCaiIU).

## Watch the talk

[Advanced ensembling techniques for time series forecasting](https://www.conf42.com/Python_2022_Pawel_Skrzypek_Anna_Warno_ensembling_techniques_time_series_forecasting) at Conf42 Python 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

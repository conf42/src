# Six models, one Walmart dataset, and why XGBoost won the forecast

Conf42 Blog, 2026-11-30. https://www.conf42.com/blog/ml2025/xgboost-walmart-sales-forecast-bakeoff

In short: Jubin Thomas of Signet Jewelers compares six regressors on Walmart weekly sales at Conf42 Machine Learning 2025; XGBoost tops the test set.

K-nearest neighbours scored a perfect 100% on the training data and then lost to XGBoost on the data it hadn't seen. At Conf42 Machine Learning 2025, Jubin Thomas, Technical Architect at Signet Jewelers with 15 years in supply chain and retail and a senior IEEE member, runs six regression models against public Walmart sales data and shows why gradient boosting came out on top for demand forecasting.

It's a short, focused talk: one dataset, one comparison, one recommendation. That makes it a clean worked example for anyone learning to evaluate forecasting models.

## Demand forecasting versus sales forecasting

Thomas separates the two. Demand forecasting estimates customer demand per store-and-item combination from history, and drives inventory planning and fewer stockouts. Sales forecasting estimates future sales from history, market trends, seasonality and external factors, and drives staffing, budgets and marketing. Both are the same maths with different consumers.

## The dataset

The Walmart dataset is publicly available and covers 45 US stores. Each row has the store, the week, weekly sales (the target), a holiday flag, temperature, fuel price, the consumer price index and unemployment. The economic indicators are what make it more interesting than a plain time series: you can test whether CPI or fuel prices carry signal beyond the calendar. The abstract notes the usual preparation, handling missing values and encoding categorical features, before a train and test split.

## The bake-off

Six models, all available off the shelf in Python. The scores are as the slides present them, training first, then test:

- **Linear regression** with degree-3 polynomial features: 97.7 and 95.8.
- **Ridge regression**, also degree 3: the same 97.7 and 95.8.
- **KNN** with three neighbours: 100 and 91.9, the classic overfitting picture.
- **Decision tree**: 97.3 and 93.3.
- **Random forest** with 75 trees: 99.1 and 95.6.
- **XGBoost regressor**: 99.9 and 97.2, the best test score in the experiment.

The abstract adds that XGBoost also beat decision tree and linear regression across MAE, MSE and RMSE. The gap between the train and test columns is the lesson as much as the winner: the model that memorises best isn't the one that forecasts best.

## What the data says

The correlation matrix shows weekly sales moving with the holiday flag, and temperature moving with fuel price. XGBoost's feature importance ranks the store and CPI as the strongest predictors, ahead of temperature and holidays. So where you sell and how prices are moving matter more than whether it was hot that week.

## Why gradient boosting won

Thomas gives three reasons: gradient boosting with regularisation that limits overfitting, effective handling of missing values and skewed distributions, and a highly tunable model with strong cross-validation support. His recommendations follow from that. Simple models are faster but less accurate. XGBoost is the pick for accurate, scalable forecasting. And since this run used basic parameters, ensembling and hyperparameter tuning should squeeze out more on harder data.

## Who should watch

Analysts and engineers starting out in retail forecasting who want a concrete model-comparison template, and students who need a reminder that a perfect training score is a warning sign. If you already tune LightGBM against Prophet for a living, this is a refresher, not a revelation.

## Related Conf42 talks

- Piotr Stepinski of infinitii ai on [forecasting time series with Polars and Deno](https://www.conf42.com/Machine_Learning_2024_Piotr_Stepinski_forecasting_timeseries).
- Madhusudan S Vadigicherla of Integra Lifesciences on [collaborative forecasting for stronger supply chains](https://www.conf42.com/Golang_2025_Madhusudan_S_Vadigicherla_supply_chain_forecasting).
- Sijo Valayakkad Manikandan of Nike on [forecasting models for retail operational resilience](https://www.conf42.com/Incident_Management_2024_Sijo_Valayakkad_Manikandan_43_forecasting_retail_resilience).

[Watch Jubin Thomas's talk](https://www.conf42.com/Machine_Learning_2025_Jubin_Thomas_forecasting_supply_chain)

[Watch the talk on YouTube](https://youtu.be/140wdsfUDcQ).

## Watch the talk

[Demand Forecasting in Supply Chain Using Artificial Intelligence Basis Machine Learning](https://www.conf42.com/Machine_Learning_2025_Jubin_Thomas_forecasting_supply_chain) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

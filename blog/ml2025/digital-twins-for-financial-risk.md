# Digital twins leave the factory floor for financial risk

Conf42 Blog, 2026-11-28. https://www.conf42.com/blog/ml2025/digital-twins-for-financial-risk

In short: Nikhil Kassetty (Intuit) at Conf42 Machine Learning 2025 builds AI digital twins of financial systems with random forests, LSTMs and reinforcement learning.

Digital twins grew up modelling jet engines and production lines. At Conf42 Machine Learning 2025, [Nikhil Kassetty](https://www.conf42.com/Machine_Learning_2025_Nikhil_Kassetty_optimization_twins_decisions), Software Engineer at Intuit working across AI, cloud and fintech, points the idea at money instead: a live, continuously updated replica of a portfolio, a payment network or a credit pipeline, with machine learning models predicting where it will break.

It's a framework talk with a model comparison, pitched at people who build risk and monitoring systems in finance.

## Static reports see yesterday

Nikhil's problem statement is one most finance engineers will nod along to. Risk scoring, asset tracking and operational reporting usually happen after the fact, in silos, on periodic snapshots. Even where digital twins exist in finance, he says, they tend to be static, fragmented and domain-specific, with no live data feed and no way to learn.

A twin in his sense is the opposite: it can represent a portfolio, a payment network, a risk model or an entire business process, it updates from live data streams, and it can simulate both the current state and possible futures. Think of it as a staging environment for your balance sheet.

## The pipeline: from feeds to features

The framework starts with real-time data: payments, loans and trades; portfolio metrics like exposure and risk scores; liquidity indicators, both internal reserve ratios and external funding availability; and market data such as volatility, interest rates and sentiment indexes pulled from APIs.

Then the unglamorous work: cleaning missing records, catching anomalies like a transaction spike that is really a system error, fixing format mismatches, and normalizing and scaling inputs so the models train properly. Feature engineering adds rolling averages, transaction patterns, liquidity shifts over time, portfolio drift and synthetic risk flags.

## Four models, two winners

Nikhil compares four models on financial data, predicting risk signals such as anomalies in transaction flow, portfolio stress and credit utilization drift:

- **Random forest classifier** for risk classification. It leads on accuracy at 95.5%, plus precision, recall and F1.
- **LSTM** for time-series patterns. Close behind, and especially strong on recall, which suits slow-building risks like liquidity dips and credit defaults.
- **Support vector machine** for separating risk tiers. Moderate, with lower recall, though still useful for binary problems with clear patterns.
- **Autoencoder** for anomaly detection without labels. Reasonable, considering it is unsupervised.

His emphasis on precision and recall is the right one for finance. A false positive blocks a good customer; a false negative lets a real risk through. You want a model that respects both.

## A twin that tunes itself

The step that makes this more than a dashboard is reinforcement learning on top. The system learns from outcomes to adjust thresholds, reallocate capital and change strategy, using feedback such as cost savings or successful risk mitigation as the reward.

Nikhil reports a 25% reduction in unplanned operational downtime, an 18% decrease in maintenance and overhead costs, a 20% improvement in asset utilization, and a 145% return on investment. He is upfront that twins need serious investment at the start and pay back over time.

## What's still hard

He lists the open problems honestly: scaling across large, multi-layered financial systems; real-time synchronization when data sources are diverse; and compatibility with legacy infrastructure. Solvable, he says, but they need continued cross-functional work.

## Who should watch

Engineers and data scientists building risk monitoring, treasury or fraud systems who want a structured way to think about simulation plus prediction. It's a framework overview, so expect architecture diagrams and model comparisons rather than code.

## Related Conf42 talks

- [Vinoth Manamala on AI-powered digital twins for smart manufacturing](https://www.conf42.com/Cloud_Native_2025_Vinoth_Manamala_digital_twins_manufacturing) shows twins in their original habitat.
- [Divakar Duraiyan on aircraft digital twins](https://www.conf42.com/Observability_2025_Divakar_Duraiyan_aircraft_digital_twins) turns flight data into predictive maintenance.
- [Piotr Stepinski on forecasting time series with Polars and Deno](https://www.conf42.com/Machine_Learning_2024_Piotr_Stepinski_forecasting_timeseries) is a hands-on take on the forecasting half.

[Watch Nikhil Kassetty's talk](https://www.conf42.com/Machine_Learning_2025_Nikhil_Kassetty_optimization_twins_decisions) at Conf42 Machine Learning 2025.

[Watch the talk on YouTube](https://youtu.be/MNN40iAQ9Jw).

## Watch the talk

[From Data to Decisions: Leveraging AI & Digital Twins for Financial Risk & Asset Optimization](https://www.conf42.com/Machine_Learning_2025_Nikhil_Kassetty_optimization_twins_decisions) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

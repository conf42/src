# ML services fail silently, so SREs need drift metrics

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/sre2025/ml-deployments-fail-silently-drift

In short: Payal Godhani of Oracle Cloud Infrastructure at Conf42 SRE 2025 on why green dashboards hide decaying ML models, and the four drifts SREs should track.

A model can be up, fast and inside its SLOs while it quietly recommends the wrong thing to every customer. At Conf42 Site Reliability Engineering (SRE) 2025, Payal Godhani, Principal Engineer at Oracle Cloud Infrastructure, argued that this is the core gap between ML and SRE: our standard signals say the service is healthy, and say nothing about whether the predictions are any good.

Her framing is two tribes. ML engineers live offline, iterate on experiments and care about accuracy. SREs live in production metrics and care about uptime and latency. When SREs inherit a model they didn't design, logs, metrics and traces tell them the pod is fine. They don't tell them the output has become biased, that the input data has shifted, or that the model has gone stale since its last retrain. As she put it, ML systems "don't always crash, but they decay".

## Put the monitor next to the model

The architecture she sketches is simple and worth copying. A model monitoring service sits beside the prediction service and ingests both the inputs and the predictions. It feeds the usual dashboards and alarms, and where ground truth eventually arrives, compares predictions against it on historical data. To an SRE it looks like any other service; the difference is that its correctness depends on live external data and its own history, not just the binary.

Her shopping-cart example mixes the two worlds on one screen: per-region latency, RMSE for how far predictions land from the truth, and real-user signals such as page views, add-to-cart and checkout conversion. That last chain is the one product people will ask about anyway.

## Four drifts, from obvious to sneaky

The most useful part of the talk is a clear taxonomy:

- **Prediction drift**: the shape of the output changes. A recommender that used to mix budget and premium items starts skewing premium, maybe because of a seasonal shopping event or an upstream change. You don't need ground truth to spot it, which makes it the first alarm bell.
- **Data drift**: live traffic no longer looks like training data, for example after the business expands into a new geography the model never saw.
- **Feature drift**: one feature's distribution moves. Her example is a location feature that flips from mostly urban to mostly rural after a regional ad campaign. Watch the features your model weighs most.
- **Feature attribution drift**: after retraining, the model starts leaning on a different feature (brand over price, in her example). Inputs can look stable while behaviour changes, so this one is the hardest to catch.

## Zero downtime means observability stays off the hot path

On deployment she keeps it practical: send live traffic to a shadow model and compare its decisions with production before flipping; run all monitoring asynchronously so it never adds inference latency; plan graceful degradation for when the model misbehaves; and make observability part of every CI/CD pipeline. For tooling she names Evidently on the open source side, and Vertex AI and Amazon SageMaker from the cloud providers.

## Who should watch

SREs and platform engineers who have been handed an inference service and a pager, and ML engineers who want to know what their on-call colleagues can and can't see. It is a conceptual talk with no live demo, so if you already run drift detection in production, you'll recognise most of it; the four-drift breakdown is still a good one to share with the team.

## Related Conf42 talks

- [Wojtek Kuberski on detecting silent failures in ML models](https://www.conf42.com/Machine_Learning_2022_Wojtek_Kuberski_detect_silent_failures_ml_models), the same problem from the data science side.
- [Bharath Reddy Baddam on bridging the MLOps gap](https://www.conf42.com/MLOps_2025_Bharath_Reddy_Baddam_bridging_mlops_gap) from research to production-ready systems.
- [Tomas Fernandez on MLOps from Jupyter to production](https://www.conf42.com/Machine_Learning_2024_Tomas_Fernandez_mlops_jupyter_production).

[Watch Payal Godhani's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Payal_Godhani_zero_downtime_ml)

[Watch the talk on YouTube](https://youtu.be/7L28dDQgvBU).

## Watch the talk

[Zero Downtime ML Deployments: SRE Techniques for Seamless Reliability](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Payal_Godhani_zero_downtime_ml) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

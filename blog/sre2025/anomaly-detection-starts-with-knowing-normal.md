# Anomaly detection starts with knowing what normal looks like

Conf42 Blog, 2026-11-29. https://www.conf42.com/blog/sre2025/anomaly-detection-starts-with-knowing-normal

In short: Gaurav Mittal of Nordstrom at Conf42 SRE 2025 maps point, contextual and collective anomalies, the methods that find them and the tools to start with.

A CPU spike at 2pm is Tuesday; the same spike at 3am is a question. That contrast sits at the centre of Gaurav Mittal's talk at Conf42 SRE 2025. Mittal, a software development engineer at Nordstrom, argues that SLO-based monitoring tells you when things have already gone wrong, and that anomaly detection, done carefully, moves some of that discovery earlier. His talk is a structured primer on what anomalies are, how to find them, and how to adopt AI in SRE without trying to boil the ocean.

## Too many signals is its own outage

The starting problem is the monitoring explosion: teams collect so many metrics that the noise hides the signal, alert fatigue sets in, and response slows. Mittal lists what AI can help with here: filtering alerts, predicting failures from historical patterns, automated remediation, capacity planning, faster root cause analysis, incident triage, and ChatOps that runs diagnostics from chat.

## Three shapes of weird

The core of the talk is a taxonomy worth keeping:

- **Point anomalies**: a single data point far from the rest, like one server's sudden CPU spike.
- **Contextual anomalies**: normal in one context, abnormal in another. Busy CPU on a workday is fine; the same at 3am is not.
- **Collective anomalies**: no single point is odd, but together they are, like latency creeping up across several services over time.

The third is the one static thresholds never catch, and the reason to bother with any of this.

## Statistics before deep learning

For detection, Mittal starts with plain statistics: z-scores against the mean, median absolute deviation against the median, moving averages and exponential smoothing. If average response time is 100 ms, a 500 ms reading stands out without any neural network. Then come machine learning methods: clustering, where a point outside the usual cluster is the outlier, and time series forecasting. He covers supervised, unsupervised and reinforcement learning, and notes unsupervised learning is the natural fit for anomaly detection because you rarely have labelled incidents.

The hard parts are honest ones: seasonality changes what normal means by hour and month, noisy data needs preprocessing, normal drifts as systems grow, so models need ongoing retraining, and AI is only as good as the data it sees.

## Overlay first, replace later

On adoption, he describes three models: an overlay that runs AI alongside existing monitoring, embedded AI features inside the platforms you already use, and automated remediation that acts on what it detects. The overlay is his recommended on-ramp, because nothing existing has to be ripped out.

For tooling he lists Prometheus, Grafana, the ELK stack, Facebook's Prophet for forecasting, and scikit-learn or TensorFlow if you build your own, alongside commercial options such as Datadog, New Relic, Dynatrace and Splunk, plus the cloud providers' built-in tools. Case studies are public ones from Netflix, LinkedIn and Uber.

## Who should watch

SREs who keep hearing "AIOps" and want a clear map of the terms before talking to vendors, and teams with a specific noise problem. It is a primer, not a build log: there is no Nordstrom system shown. The advice to pick one high-value use case, such as alert fatigue, get the data foundation right first, and iterate is the part to take away.

## Related Conf42 talks

- Yoav Nordmann on [anomaly detection with Apache Pinot and ThirdEye](https://www.conf42.com/Cloud_Native_2023_Yoav_Nordmann_anomaly_detection_apache_pinot_thirdeye) at Conf42 Cloud Native 2023.
- Chloe Caron on [using LLMs to detect anomalies](https://www.conf42.com/Large_Language_Models_LLMs_2024_Chloe_Caron_llms_detect_anomalies).
- Balakumaran Sugumar on [anomaly detection signals](https://www.conf42.com/Machine_Learning_2026_Balakumaran_Sugumar_anomaly_detection_signals).

[Watch Gaurav Mittal's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Gaurav_Mittal_slos_failute_prediction)

[Watch the talk on YouTube](https://youtu.be/sQgy-bZQOWE).

## Watch the talk

[Beyond SLOs: Proactive Failure Prediction Through Anomaly Detection](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Gaurav_Mittal_slos_failute_prediction) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

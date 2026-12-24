# Catching the data that turns a weird shade of green

Conf42 Blog, 2026-11-29. https://www.conf42.com/blog/ml2025/ensemble-anomaly-detection-data-pipelines

In short: Santosh Kumar Sana at Conf42 Machine Learning 2025 on an ensemble of statistics, VAEs and LSTMs that flags subtle anomalies in cloud data pipelines.

Threshold alerts catch the pipe that bursts. They miss the slow leak. At Conf42 Machine Learning 2025, Santosh Kumar Sana, a senior database administrator at Insight Global, presents an AI-driven anomaly detection system for cloud data pipelines that combines classic statistics with deep learning so it can flag drift that never crosses a fixed line.

His running metaphor is a river: data flowing in from everywhere, and a monitoring system that knows what clean water looks like, so it notices when the water slowly changes colour instead of waiting for obvious rubbish to float past.

## Why fixed alarms aren't enough

Modern pipelines, in Sana's framing, are sprawling networks of sources, transformations and stores spread across cloud services. Every hop is a chance for data to be transferred incorrectly, lost in transit, or interpreted differently (what one system thinks a date is, another disagrees with). Traditional monitoring is a handful of thresholds. A gradual decline or a subtle shift in distribution trips none of them, and at today's volumes nobody can spot those by eye. He cites studies putting the cost of poor data quality at around 20% of company revenue, which is why he treats this as a business problem.

## No single magic algorithm

The detection layer is an ensemble, and that's the core idea. On the statistical side: control charts with upper and lower limits, time-series forecasting that flags deviations from expected values, distribution-based methods such as Gaussian mixture models, and proximity-based methods that flag points far from their neighbours. On the deep-learning side: variational autoencoders that learn the structure of normal data and flag records they struggle to reconstruct, and LSTM networks that catch odd sequences and trend shifts over time.

The ensemble combines them with weighted averaging (weights based on each model's track record for a given anomaly type), majority voting and stacking with a meta-learner. Sana's example of why: a statistical model quickly flags a large outlier, while a deep model picks up a persistent drift in a complex relationship. Each covers the other's blind spot.

## Collect the data about the data

Monitoring coverage goes beyond the records themselves. The system collects metadata (schemas, types, timestamps, lineage), operational metrics from pipeline components (processing time, CPU, memory, network latency, error rates) and samples of the actual data at points along the pipeline. Metadata changes, he notes, are often the earliest sign something is wrong. Then comes the unglamorous part: feature engineering with cleaning, scaling, encoding, derived features like rates of change, PCA for dimensionality reduction, and per-model formatting such as sequences for the LSTMs and input vectors for the VAEs. Garbage in, garbage out still applies to the thing that detects garbage.

Architecturally it's containerised microservices (ingestion, feature engineering, statistical analysis, deep-learning inference, alerting, feedback) designed to run on AWS, Azure, GCP or hybrid setups and to scale horizontally.

## Thresholds that move with the data

Two details make the system livable. Users label flagged anomalies as right or wrong, and that feedback adjusts the models. And detection thresholds adjust dynamically as data characteristics change, which keeps false alarms down. Rollout was gradual: less critical pipelines first, using those tests to find edge cases like sudden schema changes or brand-new pipelines, then wider.

Sana reports a 40% reduction in data quality issues, 84% fewer false positives and incident detection that went from hours or days of log digging to near-instant. For a financial institution's trading data pipelines he cites a 43.7% reduction in data issues and 3.27 million dollars in annual savings. Next on his list: concept drift handling, so a new normal isn't flagged forever, better compute efficiency, and automated remediation.

## Who should watch

Data engineers and platform teams who own pipelines and are tired of learning about bad data from a dashboard consumer. ML practitioners will recognise the models; the value is in how they're combined and fed.

## Related Conf42 talks

- Shashank Reddy Beeravelly on [AI-driven data quality management with Python](https://www.conf42.com/Python_2025_Shashank_Reddy_Beeravelly_data_quality_management).
- Hardik R Patel on [high-performance multi-hop data pipelines for real-time analytics in Go](https://www.conf42.com/Golang_2025_Hardik_R_Patel_data_pipelines_analytics).
- Venkata Anil Kumar Nilisetty on [AI-powered anomaly detection and self-healing for supply chains](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Venkata_Anil_Kumar_Nilisetty_ai_powered_anomaly).

[Watch Santosh Kumar Sana's talk](https://www.conf42.com/Machine_Learning_2025_Santosh_Kumar_Sana_pipelines_quality_anomaly)

[Watch the talk on YouTube](https://youtu.be/cgYT0k5LnOc).

## Watch the talk

[AI-Powered Anomaly Detection in Cloud Data Pipelines: Revolutionizing Data Quality Management](https://www.conf42.com/Machine_Learning_2025_Santosh_Kumar_Sana_pipelines_quality_anomaly) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

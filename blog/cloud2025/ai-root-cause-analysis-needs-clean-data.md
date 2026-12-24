# AI root cause analysis starts with humans labelling the logs

Conf42 Blog, 2026-12-05. https://www.conf42.com/blog/cloud2025/ai-root-cause-analysis-needs-clean-data

In short: Nikhil Ramashasthri of Turo at Conf42 Cloud Native 2025 lays out an AI-powered RCA pipeline, from data collection and SHAP to a human feedback loop.

Before a model can find the root cause of your outage, someone has to sort your logs, metrics and old incident reports into something it can learn from. At Conf42 Cloud Native 2025, Nikhil Ramashasthri, Staff Software Engineer at Turo, made that unglamorous step the centre of his talk on AI-powered root cause analysis, and then walked through the rest of the pipeline.

The motivation is personal. His first on-call shifts leaned heavily on senior engineers, and only with time did he learn the product well enough to guess where an investigation should start. AI-powered RCA, as he frames it, is giving a machine that same learning curve, so it can surface hidden patterns and suggest a likely cause before anyone opens a log viewer.

## Three core pieces

The building blocks are machine learning that correlates patterns across very large volumes of telemetry and improves with each investigation, anomaly detection that flags deviations once baselines exist, and natural language processing for unstructured inputs like logs, feedback and support tickets.

## The pipeline, step by step

- **Data collection and preprocessing.** Aggregate logs and metrics, establish baselines, collect event data from Kubernetes, microservices and cloud providers, build ETL pipelines and do feature engineering so each issue can be scoped. He stresses that this needs human effort to categorise structured and unstructured data, and calls it the step he cannot emphasise enough.
- **Model development.** Random forests, deep learning and NLP for log analysis, with causal inference and SHAP (Shapley Additive Explanations) so the model can explain why it blamed something.
- **Real-time detection.** Kafka, Prometheus or the ELK stack in the data path, supervised learning, and graph-based dependency mapping across services.
- **Remediation and feedback.** Integrations with ServiceNow and PagerDuty for auto-ticketing, suggested fixes and runbooks, and a human loop that marks whether a proposed root cause was right before feeding it back into training.

## The honest part: challenges

Nikhil lists five obstacles: a high initial investment in storage, compute and AI expertise; data quality, since incomplete or noisy data produces inaccurate models; false positives and negatives that need continuous human validation; integration with a diverse set of existing tools; and security and privacy compliance.

He then shows a comparison table of legacy versus AI-enhanced RCA, with diagnostic accuracy rising from 78 to 95 and incident resolution time halving from eight hours to four. On one row, a one-to-ten data processing score, he adds, "but I don't quote me on that", which is the right spirit for reading the whole table: directional, not a benchmark.

## Who should watch

SREs and platform teams curious about AIOps who want a realistic view of what it takes, rather than a vendor demo. The talk will not tell you which product to buy, but it will tell you which data you need to start collecting now.

## Related Conf42 talks

- [David McNerney and Daniel Raskin on finding root cause in distributed systems](https://www.conf42.com/Site_Reliability_Engineering_SRE_2026_David_McNerney_Daniel_Raskin_root_cause_distributed_systems) at Conf42 SRE 2026.
- [Birol Yildiz on AIOps approaches to reduce alert noise](https://www.conf42.com/DevSecOps_2024_Birol_Yildiz_aiops_alert_noise) at Conf42 DevSecOps 2024.
- [Yoav Nordmann on anomaly detection with Apache Pinot and ThirdEye](https://www.conf42.com/Cloud_Native_2023_Yoav_Nordmann_anomaly_detection_apache_pinot_thirdeye) at Conf42 Cloud Native 2023.

[Watch Nikhil Ramashasthri's talk](https://www.conf42.com/Cloud_Native_2025_Nikhil_Ramashasthri_intelligence_diagnostics_troubleshooting), part of [Conf42 Cloud Native 2025](https://www.conf42.com/cloud2025).

[Watch the talk on YouTube](https://youtu.be/MyV0JLQN7w4).

## Watch the talk

[AI-Powered Root Cause Analysis: Transforming Problem-Solving with Data-Driven Insights](https://www.conf42.com/Cloud_Native_2025_Nikhil_Ramashasthri_intelligence_diagnostics_troubleshooting) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

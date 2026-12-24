# Self-healing ETL pipelines and the metadata they need

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/golang2025/ai-etl-self-healing-pipelines

In short: Sudhakar Kandhikonda of Lord Abbett at Conf42 Golang 2025 on AI across extract, transform and load, from source detection to self-healing pipelines.

Ask a data engineer where their week went and the honest answer is often a pipeline that broke because a column changed type. At Conf42 Golang 2025, Sudhakar Kandhikonda of Lord Abbett, who has 18 years in data warehousing and data engineering, walked through how machine learning is being applied to every phase of ETL, and why the most interesting piece is the pipeline that diagnoses and fixes its own failures.

It's a short, numbers-heavy survey talk. Go doesn't feature; the subject is data integration architecture, with a particular eye on Indian enterprises.

## The problem is preparation, not analysis

Sudhakar opens with the data explosion, framed around India: high AI adoption among Indian enterprises and fast-growing data volumes. The operational complaint is familiar anywhere. Engineers spend a large share of their time preparing data and troubleshooting ETL jobs designed when a gigabyte-scale warehouse counted as big. His argument is that those systems won't stretch to current volumes without rethinking.

He anchors the benefits in a 2024 study in the journal Decision Support Systems that analysed 287 enterprise data integration implementations, and reports processing-efficiency, error-reduction and cost figures from it.

## Four parts of an AI-enhanced pipeline

The architecture has four components:

- **Ingestion** that handles many formats at once, including nested JSON and industry-specific EDI variants.
- **A machine-learning subsystem** where transformer models predict the right transformation path for data structures they haven't seen before.
- **A metadata repository**, which he ties to much higher pipeline reliability.
- **Self-healing mechanisms**, which he credits with cutting average downtime per incident from 6.4 hours to 23.7 minutes.

## Extract, transform, load, each with a model

On extraction he covers machine-learning source discovery for onboarding new data sources faster, adaptive scheduling that balances load on source systems, and format recognition for unfamiliar formats after training on a modest set of examples. Transformation brings pattern recognition to automate recurring transformations, anomaly detection for data quality, and predictive cleansing that resolves issues which used to need a human. Loading becomes a decision engine: choosing the target, partitioning dynamically and optimising in real time, which he links to better query performance and lower storage cost.

## The pipeline that pages itself, then fixes it

The section worth watching is self-healing. Neural networks trained on pipeline telemetry predict integration failures before they hit downstream systems. Because most failures follow recognisable patterns, many can be fixed with predefined remediations. And reinforcement learning, in his telling, resolves more incidents autonomously than simpler machine-learning approaches. The upshot is fewer tickets that need a human at all.

The quiet dependency running through all of it is metadata. A self-healing pipeline is only as clever as what it knows about its sources, so his advice to build a solid metadata foundation first is the most practical line in the talk.

## Mind the technical debt and the skills gap

Sudhakar is candid about the obstacles. Large organisations carry thousands of transformation scripts, many with hardcoded business logic nobody has reviewed in a long time; skills in AI and machine learning are scarce, even in a talent hub; and automated processing invites more regulatory scrutiny. His recommended path: start with high-value use cases, enrich metadata, add feedback loops, keep humans over critical steps, and invest in skills. He closes with forecasts for reinforcement learning, natural-language integration interfaces and more autonomous data ecosystems by 2030.

The figures come thick and fast and aren't individually sourced beyond the study he names, so treat them as directional.

## Who should watch

Data engineers and architects planning a modernisation of legacy ETL, and managers who need a vocabulary for AI-assisted pipelines. If you want code or tool names, this isn't the talk; pair it with something hands-on.

## Related Conf42 talks

- [Sruthi Erra Hareram on Kube-native ETL at scale with PySpark and Airflow](https://www.conf42.com/Kube_Native_2025_Sruthi_Erra_Hareram_etl_airflow_optimization), the hands-on companion.
- [Gaurav Mittal on using AI to optimise ETL pipelines](https://www.conf42.com/Large_Language_Models_LLMs_2025_Gaurav_Mittal_etl_pieplines).
- [Srinivas Murri on smart data pipelines and AI automation in data engineering](https://www.conf42.com/DevOps_2025_Srinivas_Murri_smart_data_pipelines).

[Watch Sudhakar Kandhikonda's talk](https://www.conf42.com/Golang_2025_Sudhakar_Kandhikonda_etl_ai_pipelines)

[Watch the talk on YouTube](https://youtu.be/NbZ_dfUQA-0).

## Watch the talk

[AI-Driven ETL Evolution: Harnessing Machine Learning for Scalable, Intelligent Data Pipelines](https://www.conf42.com/Golang_2025_Sudhakar_Kandhikonda_etl_ai_pipelines) at Conf42 Golang 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

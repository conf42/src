# Moving fraud detection from rules to a real-time ML pipeline

Conf42 Blog, 2026-11-30. https://www.conf42.com/blog/ml2025/fraud-detection-rules-to-ml-pipeline

In short: Sudhakar Kandhikonda of Lord Abbett walks through an AI fraud detection build at Conf42 Machine Learning 2025, from Kafka ingestion to graph analysis of fraud rings.

Fraud that takes 27 hours to spot has usually left the building. At Conf42 Machine Learning 2025, Sudhakar Kandhikonda, Senior Software Engineer at Lord Abbett with 18 years in data engineering, presents a case study of a financial institution replacing rule-based fraud detection with a real-time, multi-layered ML system, and the headline is detection time falling from hours to seconds, early enough to stop most fraudulent funds before they move.

He presents it as an implementation at a leading financial institution, without naming it. The talk is dense with metrics; the architecture is the part that transfers.

## What was broken

The legacy setup had four problems: high false positive rates, data siloed across systems, long detection delays, and customers paying for all of it in friction. Annual fraud losses ran above 25 million dollars and satisfaction was sliding. He cites research that siloed data misses the connection patterns behind a large share of complex fraud, and the ACFE estimate that organisations lose about 5% of revenue to fraud each year, with financial services the most targeted sector.

## Three layers of plumbing

The data integration framework unified 17 disparate systems, including core banking, card processing, digital channels and CRM. It has three layers: a standardisation layer whose ETL pipelines normalise 14 different data formats, Apache Kafka streaming across a cluster of brokers, and a data lake holding 37 months of history for analytics. The legacy mess explains the effort: 23 timestamp conventions and nine incompatible transaction classification schemes. Anyone who has joined two banking systems on a date field will wince in sympathy.

## The ML pipeline and decision engine

The ML core has four parts. Feature engineering tracks 237 behavioural indicators across transactions, user behaviour, devices and network patterns. Continuous retraining feeds confirmed fraud cases back in with updates every eight hours. Ensemble modelling combines supervised algorithms (a gradient-boosting model performed best) with unsupervised anomaly detection that looks for statistical outliers across many dimensions at once.

A real-time decision engine turns scores into millisecond-level actions. The point is timing: intervention before funds leave the institution, in the large majority of fraudulent attempts, against a tiny fraction with the old system.

## The hard parts

Three challenges get their own slide. Data quality, which needed hundreds of normalisation rules and quality checks. Latency, solved by profiling bottlenecks and parallel processing until evaluation fit the real-time budget. And explainability: regulators across 17 jurisdictions wanted clear reasons for declined transactions, so the team built a custom framework that produces human-readable explanations of model decisions.

## Graphs, federation and what comes next

The innovations section is the most interesting technically. Adaptive feature engineering proposes and tests new indicators every month. Federated learning lets seven participating institutions train together on a much larger pool of fraud examples without sharing raw data, using secure multi-party computation. Graph-based network analysis maps relationships between accounts and found 34 previously undetected fraud rings.

Next on his list: behavioural biometrics such as typing patterns and device handling, voice analysis to catch social engineering in call centres, cross-channel correlation, and post-quantum cryptography with the NIST-standardised CRYSTALS-Kyber and Dilithium algorithms.

## Who should watch

Data engineers building streaming fraud or risk platforms, and fintech architects who need a reference design for ingestion through decisioning. The auto-transcript garbles some of the figures, so check the slides if you plan to cite a number.

## Related Conf42 talks

- Vinod Upputuri of Mastercard on [AI-powered fraud detection with advanced ML techniques](https://www.conf42.com/DevOps_2025_Vinod_Upputuri_ai_fraud_machine).
- Surendra Lakkaraju of Amazon on [real-time risk scoring for fraud prevention](https://www.conf42.com/Cloud_Native_2025_Surendra_Lakkaraju_intelligence_protection_authentication).
- Sandeep Jarugula of U.S. Bank on [fraud detection in cloud-native financial systems](https://www.conf42.com/Cloud_Native_2025_Sandeep_Jarugula_fraud_detection_analytics_security).

[Watch Sudhakar Kandhikonda's talk](https://www.conf42.com/Machine_Learning_2025_Sudhakar_Kandhikonda_fraud_detection)

[Watch the talk on YouTube](https://youtu.be/1hQbvub2FvA).

## Watch the talk

[AI-Enhanced Fraud Detection: Transforming Financial Services with Real-Time Analytics and Machine Learning](https://www.conf42.com/Machine_Learning_2025_Sudhakar_Kandhikonda_fraud_detection) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

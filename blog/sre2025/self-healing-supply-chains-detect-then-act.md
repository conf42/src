# A self-healing supply chain needs detection, action and a human

Conf42 Blog, 2026-12-01. https://www.conf42.com/blog/sre2025/self-healing-supply-chains-detect-then-act

In short: Venkata Anil Kumar Nilisetty of Cognizant at Conf42 SRE 2025 on GNNs, transformers, Flink and Airflow for supply-chain anomaly detection and automated remediation.

Supply chains are graphs, so it makes sense to look for trouble with graph models. At [Conf42 SRE 2025](https://www.conf42.com/sre2025), Venkata Anil Kumar Nilisetty, a Java full stack lead developer at Cognizant, presents an AI framework that detects supply-chain anomalies with graph neural networks and transformers, explains them, and then fixes what it can automatically through orchestrated workflows, with humans kept in the loop over chat.

It is a compact, architecture-level talk, packed with results figures. Think of it as a reference design for an SRE-style detect, analyse, remediate, learn loop applied to logistics.

## Disruption cascades

The problem statement is about interconnection. Large companies work with thousands of suppliers across many countries, so a failing node rarely stays local: Nilisetty cites research that a single disruption can cascade into nearly half of downstream operations. Reactive approaches, where someone notices a shortage after it happens, no longer keep up.

## Streams first, models second

The foundation is a real-time event processing layer: Apache Flink and Kafka Streams handling large event volumes at millisecond latencies, orchestrated on Kubernetes with Knative for event-driven scaling. Without fresh events, the cleverest model in the world is just writing history.

On top sit two model families. Graph neural networks fit the shape of the data, since suppliers, shipments and transactions form a network, and he reports high accuracy with far fewer false positives than traditional methods. Transformer models handle the time-series side, flagging many anomalies well ahead of conventional methods, and fine-tuning reportedly works with only a couple of hundred labelled anomalies, which matters in a domain where labelled incidents are scarce.

## Explain it, or nobody acts on it

The section on explainability is the one SREs should steal. Powerful models need to justify themselves to the operators who will act on their alerts. The framework uses SHAP values to show which features drove a prediction (a few top features usually dominate, which cuts investigation time), counterfactual explanations so operators can run what-if scenarios before intervening, and attention visualisations that highlight suspicious nodes in the transaction graph. An alert that says why is an alert that gets acted on.

## From alert to fix

Detection is only half the job. Apache Airflow orchestrates remediation workflows that adapt to the disruption scenario, and Nilisetty reports mean time to resolution falling from about 27 hours to under five. The same loop drives automated inventory rebalancing (fewer stockouts, less excess stock) and Hyperledger Fabric smart contracts that validate transactions between parties, enforce compliance checks automatically and shrink dispute counts and settlement times.

Humans stay in the picture through ChatOps bots in Slack and Microsoft Teams that cut the time to make people aware of an issue, a knowledge base that helps operators resolve recurring issues faster, and continuous learning loops that reduce false positives quarter over quarter.

## Read the numbers as the speaker's

The talk closes with headline results across fraud, disruption duration, inventory metrics and detection speed. They are presented as outcomes of the framework, without a detailed account of the datasets or deployments behind them. Useful as targets and talking points; verify against your own pilot before quoting them upward. His conclusion is the part that holds regardless of the figures: supply-chain resilience has to be automated, but also explainable, secure and human-centred.

## Who should watch

Data and platform engineers in logistics, retail or manufacturing, and SREs curious how the incident loop they know translates to physical operations. If you want implementation detail on the GNN or transformer models, this stays at the block-diagram level.

## Related Conf42 talks

- [Anomaly Detection with Apache Pinot & ThirdEye](https://www.conf42.com/Cloud_Native_2023_Yoav_Nordmann_anomaly_detection_apache_pinot_thirdeye), Yoav Nordmann (Tikal Knowledge), Conf42 Cloud Native 2023
- [Demand Forecasting in Supply Chain Using Artificial Intelligence Basis Machine Learning](https://www.conf42.com/Machine_Learning_2025_Jubin_Thomas_forecasting_supply_chain), Jubin Thomas (Signet Jewelers), Conf42 Machine Learning 2025
- [Building a KPI-Agnostic Anomaly Detection Pipeline for Retail Operations at Scale](https://www.conf42.com/MLOps_2026_Priyank_Jain_anomaly_detection_retail), Priyank Jain (Boost Mobile / Echostar Corporation), Conf42 MLOps 2026

[Watch Venkata Anil Kumar Nilisetty's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Venkata_Anil_Kumar_Nilisetty_ai_powered_anomaly)

[Watch the talk on YouTube](https://youtu.be/yRu07ppC230).

## Watch the talk

[AI-Powered Anomaly Detection and Self-Healing Systems for Resilient and Efficient Supply Chains](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Venkata_Anil_Kumar_Nilisetty_ai_powered_anomaly) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

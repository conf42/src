# Batch jobs are too slow for fraud, so put Kafka in front of the model

Conf42 Blog, 2026-12-08. https://www.conf42.com/blog/prompt2024/kafka-feeding-real-time-ai-pipelines

In short: SreenivasaRao Jagarlamudi (JPMorgan Chase & Co) at Conf42 Prompt Engineering 2024 on Kafka, secure proxies and zero trust for real-time AI pipelines.

A fraud model that scores yesterday's transactions is a very expensive history lesson. At Conf42 Prompt Engineering 2024, SreenivasaRao Jagarlamudi, Software Engineer at JPMorgan Chase & Co, argued that real-time AI needs a streaming backbone, and walked through how Apache Kafka, secure proxies and zero trust architecture fit together into a data pipeline AI can act on as events happen.

Set expectations: this is an architecture overview, not an implementation guide. There is no code, no benchmark and little about prompts specifically; the abstract's promise of millions of prompts per second becomes, in the talk, Kafka's general capacity for millions of messages. Watch it as a map of the pieces.

## Why isn't batch good enough?

Traditional systems collect data, store it, and process it at set intervals. That works for reporting, but in finance and healthcare a delay can mean a missed opportunity or a risk to security and safety, and batch systems tend to need costly hardware upgrades as volumes grow. His examples are the familiar ones: flagging unusual bank transactions as they happen, helping doctors with quick decisions during surgery, and e-commerce recommendations driven by every click.

Kafka, in his framing, is the central hub that gathers, stores and distributes those events continuously, with replication and fault tolerance so data keeps flowing when something breaks. He quotes processing latencies below 10 milliseconds.

## Which Kafka pieces matter for AI?

- **Kafka Streams** (the stream processing API) for joining, aggregating and transforming streams in custom applications, such as continuously analysing transaction patterns for anomalies.
- **ksql**, the SQL-like query language, for filtering and transforming live data without writing a streams app. "If you wanted to filter specific type of transactions in a financial application We could use ksql to pull only the data we need in real time without heavy processing," SreenivasaRao Jagarlamudi said at Conf42 Prompt Engineering 2024.
- **Kafka Connect** for moving data between Kafka and warehouses, data lakes and on-prem databases with pre-built or custom connectors. He cites up to a 50 percent improvement in data scalability, and a retail company that wired its machine learning models to Kafka Connect for real-time inventory and cut stockouts.

## What use cases does he walk through?

Anomaly detection gets the most time: unusual logins, irregular transactions, system performance issues, where responding instantly is the whole value. Then natural language processing on text streams (chatbots, sentiment analysis, content filtering), predictive maintenance that spots failures before they cause downtime, and decision support systems that pull data from many sources for finance, healthcare and operations.

## How do you secure a streaming AI pipeline?

Two layers. Secure proxies sit between components as intermediaries that enforce security policies, monitor traffic and hide the systems behind them, which helps with GDPR and CCPA compliance and with breach risk. He claims they are optimised so they do not add significant latency.

Then zero trust: every user, device and application is untrusted by default, inside the network or out. Every data access request is authenticated and encrypted, verification is continuous, and enforced encryption plus secure authentication closes off man-in-the-middle attacks.

## Best practices

His closing checklist is short and sensible: event-driven, microservice designs for real-time complexity; encryption, security policies and zero trust throughout; tuning topic partitioning and replication factors for throughput and latency; and continuous monitoring and alerting on both pipeline performance and security events.

## Who should watch

Engineers and architects new to streaming who are about to feed live data to models and want the vocabulary in one sitting. Kafka veterans will know most of it already.

## Related Conf42 talks

- Tim Spann of Zilliz on [codeless generative AI pipelines](https://www.conf42.com/Prompt_Engineering_2024_Tim_Spann_codeless_ai_automation).
- Bobur Umurzokov of GlassFlow on [real-time data for generative feedback loops](https://www.conf42.com/Prompt_Engineering_2024_Bobur_Umurzokov_realtime_data_automation).
- Muralidhar Basani of Aiven on [simplifying Kafka governance](https://www.conf42.com/DevSecOps_2023_Muralidhar_Basani_simplifying_kafka_governance) at Conf42 DevSecOps 2023.

[Watch SreenivasaRao Jagarlamudi's talk](https://www.conf42.com/Prompt_Engineering_2024_SreenivasaRao_Jagarlamudi_ai_workflows_kafka)

[Watch the talk on YouTube](https://youtu.be/zYndNpm5558).

## Watch the talk

[Optimizing AI Workflows with Kafka, Secure Proxies, and Modern Architectures in Prompt Engineering](https://www.conf42.com/Prompt_Engineering_2024_SreenivasaRao_Jagarlamudi_ai_workflows_kafka) at Conf42 Prompt Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

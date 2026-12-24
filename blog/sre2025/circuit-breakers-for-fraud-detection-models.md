# Fraud models need circuit breakers and a rule-based fallback

Conf42 Blog, 2026-12-01. https://www.conf42.com/blog/sre2025/circuit-breakers-for-fraud-detection-models

In short: Prakash Vanga of Sriven Technologies at Conf42 SRE 2025 on SRE patterns for real-time AI fraud detection, from circuit breakers to multi-dimensional SLOs.

When the fraud model is slow, the customer's card payment is slow, so an ML model on the payment path has to be engineered like any other critical dependency. At Conf42 Site Reliability Engineering 2025, Prakash Vanga of Sriven Technologies, an AWS data engineer with 13 years in cloud and identity, walked through the SRE patterns his team used for cloud-native AI fraud detection: streaming, circuit breakers, ML-aware observability and SLOs that measure more than uptime.

Where [Sasidhar Reddy Somula](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Sasidhar_Reddy_Somula_real_time_fraud) at the same event focused on which models catch what, this talk is about keeping those models running at payment speed.

## From batch to stream

The starting point was batch analysis that ran hours after transactions happened, producing late detection and frustrated customers caught by false positives. The team moved to a streaming architecture on Kafka, added a feature store for low-latency access to historical context, and served models as auto-scaling microservices for real-time inference.

None of that is exotic. The interesting part is what they had to add once models were in the hot path.

## AI systems fail in new ways

Prakash's resilience patterns are the heart of the talk:

- **Circuit breakers** that detect an overwhelmed model and fall back to a simpler rule-based system, so transactions keep flowing instead of cascading into timeouts.
- **Graceful degradation**: critical fraud checks always run, while deeper analysis can be paused under peak load.
- **Automated canary analysis**: new models get a small slice of traffic first, with latency and false-positive rates watched before full rollout.

The rule-based fallback is the quietly important idea. Teams spend years replacing rules with models, then discover the rules are still the best safety net when the model misbehaves.

## Observability for models, not just hosts

Standard monitoring could not explain model behaviour or tie it to business impact, so the team built a specialised stack. It tracks inference latency, prediction confidence and compute usage per model version; watches for data drift in input features; uses explainability tooling to show why a transaction was flagged; and correlates technical metrics with fraud losses and customer friction.

## SLOs with more than one axis

Uptime alone does not describe a fraud system, so their SLO framework combines availability at 99.9%, detection latency under 200 milliseconds, a false-positive rate below 0.5%, a detection rate above 98%, and explainability with reason codes for every decision. The value of writing all five down is that trade-offs between depth of analysis and real-time speed become explicit decisions instead of arguments.

## Chaos testing without losing real money

Breaking production is not an option when failures cost money immediately. The team runs hypothesis-driven chaos experiments in replica environments with synthetic transactions mimicking normal and fraudulent behaviour, checking that degradation paths, fallbacks and recovery actually work.

Reported results: a 78% reduction in detection time, false positives down 63%, 99.99% availability and a 42% cost reduction. The talk closes with compliance as code (infrastructure as code, model governance, automated audit trails) and a three-step plan: assess gaps, build foundational patterns, measure business impact.

## Who should watch

SREs and platform engineers who are about to put an ML model on a latency-critical path, in payments or anywhere else. The patterns are general; fraud just makes the stakes obvious.

## Related Conf42 talks

- [Sandeep Katuri on AI-powered fraud detection in cloud-native digital payments](https://www.conf42.com/Cloud_Native_2025_Sandeep_Katuri_fraud_detection_digital_payments_security) at Conf42 Cloud Native 2025.
- [Satyanandam Kotha on a real-time architecture against e-commerce review manipulation](https://www.conf42.com/Machine_Learning_2025_Satyanandam_Kotha_fraud_architecture_detection) at Conf42 Machine Learning 2025.

[Watch Prakash Vanga's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Prakash_Vanga_building_financial_fortresses), part of [Conf42 SRE 2025](https://www.conf42.com/sre2025).

[Watch the talk on YouTube](https://youtu.be/5uZi0W938KQ).

## Watch the talk

[Building Financial Fortresses: Scaling Cloud-Native AI for Real-Time Fraud Detection](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Prakash_Vanga_building_financial_fortresses) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

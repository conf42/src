# Two-tier neural ranking for recommendations under 50 ms

Conf42 Blog, 2026-12-05. https://www.conf42.com/blog/chaos2025/two-tier-neural-ranking-real-time-personalization

In short: Vedant Agarwal of Walmart Global Tech at Conf42 Chaos Engineering 2025 on L1 embedding retrieval, L2 sequence re-ranking and the ops that keep it under 50 ms.

A recommendation that arrives after the user has scrolled past is a recommendation nobody sees. At Conf42 Chaos Engineering 2025, Vedant Agarwal, senior software engineer in search at Walmart Global Tech, explained the two-tier neural ranking design behind real-time personalization and the operational work that keeps end-to-end responses under 50 milliseconds.

The talk is a clear architectural overview of the pattern, with the infrastructure around it, rather than a disclosure of a specific production system. The figures he quotes are framed as observed results and findings from studies, and that's how they're reported here.

## Why real time is hard

Agarwal names three problems. Clickstreams and transaction logs are noisy and inconsistent, which hurts model accuracy. Scale means millions of concurrent interactions without losing responsiveness. And model drift never stops: a seasonal shift changes behaviour faster than a quarterly retrain can follow.

## Split retrieval from precision

The core idea is decoupling. **L1, candidate generation**, projects user behaviour and item attributes into a shared embedding space and uses approximate nearest neighbour search to pull a broad candidate set fast. His example: a corpus of more than a million items filtered to candidates in under 10 milliseconds. The point of L1 is to be cheap enough that L2 only has to look at a short list.

**L2, precision re-ranking**, uses sequence models such as LSTMs or transformers to combine long-term history with the current session. Attention lets recent clicks weigh more than old ones, so the ranking follows what the user is doing right now. He cites an increase in click-through rate of about 20 percent from this kind of dynamic re-ranking.

It's the same reason search engines don't run the expensive model over the whole index: you spend the compute where the shortlist is.

## Latency is an engineering budget

Getting under 50 ms end to end means trading some model complexity for speed without losing quality. In the talk, optimised inference pipelines with asynchronous processing and caching take latency from around 70 ms down to 45 ms. Auto-scaling and load balancing, watched in real time, keep it there under load.

The surrounding stack is familiar to anyone who runs streaming systems: Kafka and Apache Flink to ingest clicks and purchases continuously, microservices in Docker on Kubernetes for modular scaling and fault isolation, live feature engineering on session attributes (normalisation, feature crosses, embeddings), and Prometheus and Grafana for alerting on anomalies.

## Shipping models without breaking the page

Deployment gets its own section. KPIs and automated anomaly alerts catch deviations early, scheduled retraining deals with drift, blue-green and rolling deployments avoid downtime, canary releases on Kubernetes test updates before a full rollout, and A/B tests tied into CI/CD measure each change's real impact. On the business side, he reports outcomes such as a 15 percent increase in conversion and a 25 percent improvement in CTR.

He ends with what's next: multimodal personalization that mixes product images with text, federated learning that keeps data local for privacy and latency, and hybrid systems that pair rules with models for better interpretability.

## Who should watch

Engineers moving into recommendation or search ranking who want the standard two-stage architecture explained in one sitting, and platform engineers who will be asked to keep such a system fast. ML researchers will find the model section high level.

## Related Conf42 talks

- [ML-Powered Search & Recommendation 101: From Core Concepts to Scalable Systems](https://www.conf42.com/Machine_Learning_2025_Sergey_Polyashov_recommendation_search_scalable) by Sergey Polyashov at Conf42 Machine Learning 2025.
- [Vector Ops: How to run vector embedding-powered apps in production](https://www.conf42.com/Machine_Learning_2023_Daniel_Svonava_vector_ops_embeddingpowered_apps) by Daniel Svonava at Conf42 Machine Learning 2023.
- [Scaling Kafka on Kubernetes: Cloud-Native Streaming for 100,000+ Messages Per Second](https://www.conf42.com/Kube_Native_2025_Shalini_Katyayani_Koney_kafka_streaming_scalable) by Shalini Katyayani Koney at Conf42 Kube Native 2025.

[Watch Vedant Agarwal's talk](https://www.conf42.com/Chaos_Engineering_2025_Vedant_Agarwal_personalization_ranking_systems)

[Watch the talk on YouTube](https://youtu.be/l0qOZv6rz54).

## Watch the talk

[Real-Time Personalization at Scale: Neural Ranking Systems and Operational Breakthroughs](https://www.conf42.com/Chaos_Engineering_2025_Vedant_Agarwal_personalization_ranking_systems) at Conf42 Chaos Engineering 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

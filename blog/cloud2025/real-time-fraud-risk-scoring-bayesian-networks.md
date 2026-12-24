# Fraud scoring with reinforcement learning and Bayesian networks

Conf42 Blog, 2026-12-05. https://www.conf42.com/blog/cloud2025/real-time-fraud-risk-scoring-bayesian-networks

In short: Surendra Lakkaraju of Amazon at Conf42 Cloud Native 2025 on dynamic e-commerce fraud risk scoring with RL, Bayesian networks and real-time pipelines.

Static fraud rules lose to attackers who change tactics every week. At Conf42 Cloud Native 2025, Surendra Lakkaraju, Senior Software Development Engineer at Amazon, presented a framework for dynamic risk scoring of e-commerce transactions that combines reinforcement learning, Bayesian networks and a real-time processing architecture, with the explicit goal of catching more fraud without adding friction for honest shoppers.

The talk is a dense architecture overview, around twenty minutes, packed with throughput and accuracy figures. It describes the framework in general terms and does not tie it to a named Amazon product.

## Why static scoring breaks

Surendra sets the scene with the scale of the problem: roughly 5.7 trillion dollars in global e-commerce volume in 2024, fraud attempts at 1.8% of online revenue, a 307% surge in account takeover attacks, and 6.4 billion dollars lost to card-not-present fraud. Static rule-based scoring cannot keep up, and every extra check risks hurting the checkout experience customers expect.

## Four ideas in the framework

- **Multi-layer validation.** Each transaction passes through a chain of gates that mix rule-based checks with ML analysis.
- **Rich real-time signals.** Thousands of signals per transaction, spanning transaction patterns, user behaviour and merchant risk profiles.
- **Behavioural analysis.** Device fingerprinting and network analysis to spot VPN use and bot activity within milliseconds.
- **Continuous evolution.** Self-optimising models and dynamic thresholds that adapt to new tactics and learn from transaction outcomes.

## The machinery

The architecture has three layers: data ingestion with tight latency targets, an AI/ML processing engine with load balancing across a distributed node network, and dynamic threshold management that adjusts hundreds of thresholds every hour. On top sit a reinforcement learning component, whose reward function balances false positives, detection, customer satisfaction and network performance, and a Bayesian network that models probabilistic relationships between risk indicators.

Two engineering details are worth stealing. Class imbalance is brutal in fraud, where only a small fraction of transactions are fraudulent, so the system uses Borderline-SMOTE combined with adaptive synthetic sampling to rebalance training data. And model drift gets dedicated monitoring across sliding windows from one hour to 90 days, with 12 parallel A/B evaluation groups before new detectors ship. Materialised views refreshed roughly every 200 milliseconds keep the feature queries fast.

## Reading the results

The headline outcomes are strong: false positive rates down from 2.4% to 1.42%, and customer satisfaction scores up from 30% to 75%. Be aware that throughput and latency figures shift between slides, from 42,000 transactions per second in one place to about 2,000 concurrent transactions in another, so treat individual numbers as illustrative and focus on the design.

## Who should watch

Engineers building risk, trust and safety, or payments systems who want a reference architecture that goes beyond a single classifier. The resampling and drift-monitoring sections apply to any ML problem with rare positives.

## Related Conf42 talks

- [Surendra Lakkaraju on ML for e-commerce fraud](https://www.conf42.com/Machine_Learning_2025_Surendra_Lakkaraju_ecommerce_fraud) at Conf42 Machine Learning 2025, a companion talk from the same speaker.
- [Sridhar Muthineni on AI fraud detection in Go fintech systems](https://www.conf42.com/Golang_2026_Sridhar_Muthineni_driven_fraud_detection) at Conf42 Golang 2026.
- [Siva Prakash on graph-based observability for financial systems](https://www.conf42.com/Observability_2025_Siva_Prakash_financial_anomaly_graph) at Conf42 Observability 2025.

[Watch Surendra Lakkaraju's talk](https://www.conf42.com/Cloud_Native_2025_Surendra_Lakkaraju_intelligence_protection_authentication), part of [Conf42 Cloud Native 2025](https://www.conf42.com/cloud2025).

[Watch the talk on YouTube](https://youtu.be/d4Nkmlfv9OQ).

## Watch the talk

[Cloud-Native AI for Fraud Prevention: Real-Time Risk Scoring with Machine Learning and Bayesian Networks](https://www.conf42.com/Cloud_Native_2025_Surendra_Lakkaraju_intelligence_protection_authentication) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

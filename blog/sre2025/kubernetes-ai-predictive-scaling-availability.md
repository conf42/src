# Kubernetes plus ML models that scale before the spike lands

Conf42 Blog, 2026-12-02. https://www.conf42.com/blog/sre2025/kubernetes-ai-predictive-scaling-availability

In short: Nikhil Kassetty of Intuit at Conf42 SRE 2025 on pairing Kubernetes with LSTM forecasting, isolation forests and RL placement for availability and low latency.

Reactive autoscaling has a built-in delay: by the time CPU spikes and the scaler reacts, users already feel the lag. At Conf42 SRE 2025, Nikhil Kassetty, a software engineer at Intuit working across cloud, AI and fintech, made the case for layering machine learning models on top of Kubernetes so the cluster scales, places workloads and fails over on predictions instead of alarms.

It's a short architecture talk with a clear structure. Expect a model zoo and a set of results, not a code walkthrough.

## Kubernetes is the muscle

Nikhil starts with what Kubernetes already gives you: autoscaling, self-healing when a container crashes, rolling updates without downtime, service discovery and load balancing, affinity rules to place pods on the right nodes, and security policies with resource limits as guardrails. His complaint is that all of it is reactive. Alerts fire, logs get read, users complain, then things get fixed.

## The brain: four models, four jobs

The architecture adds three layers. Live metrics and logs from the cluster (CPU, memory, pod status, traffic) feed an ML layer, which feeds a decision engine that triggers scaling, moves workloads or raises alerts, and learns from each decision. The models are specific:

- **LSTM** for forecasting resource spikes, so scale-up happens before load arrives.
- **Isolation forest** for anomaly detection, aimed at things like cryptojacking and container escapes.
- **PPO reinforcement learning** for workload placement, which he says improved resource usage by 18%, a number he defends as big at cluster scale.
- **Random forest** for predicting which components are likely to fail.

The pitch for forecasting is simple: scale up or down proactively, respond in sub-second time, and avoid over-provisioning at the same time.

## Security is an availability feature

Nikhil argues that security threats are what bring systems down fastest, so detection belongs in the reliability stack. Behavioural detection watches containers and pods for crypto mining, privilege escalation and odd file access. API monitoring flags deviations in how internal and external APIs are called. Network anomaly detection looks for exfiltration and DDoS patterns with a low false-positive rate. In his setup, threats are mitigated in under three seconds.

## Recovery plans written on the spot

The disaster recovery section replaces static playbooks with generated ones. The system scans for early warnings such as disk issues, memory leaks and degraded node health, a risk engine scores them, and a recovery plan is produced for the live cluster state. Failover runs on demand or automatically, with an RTO under 15 minutes and, thanks to real-time replication, an RPO under five minutes.

The results slide spans industries: an e-commerce platform cutting infrastructure costs by 31% at 99.99% uptime, a financial services deployment reducing incidents by 45%, IoT edge workloads cutting data transfer costs by 40%, and pharma supply chains kept stable during disruption.

He ends on autonomy: AI agents making live infrastructure decisions, explainable AI so every scaling or blocking action is traceable, and federated learning across clusters. Engineers move from operators to strategists, writing training data instead of rules.

## Who should watch

Platform teams curious about predictive autoscaling and ML-driven anomaly detection on Kubernetes. It is light on implementation detail, so treat it as a map of which model fits which job and go deeper from there.

## Related Conf42 talks

- [Chris Nesbitt-Smith on proactive cluster autoscaling in Kubernetes](https://www.conf42.com/Cloud_Native_2023_Chris_NesbittSmith_proactive_cluster_autoscaling_kubernetes), the non-ML way to get ahead of demand.
- [Joshua Fox on Kubernetes scaling beyond HPA and VPA](https://www.conf42.com/Observability_2026_Joshua_Fox_kubernetes_autoscaling_reliability).
- [Birol Yildiz on AIOps approaches to reduce alert noise](https://www.conf42.com/DevSecOps_2024_Birol_Yildiz_aiops_alert_noise).

[Watch Nikhil Kassetty's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Nikhil_Kassetty_ensuring_high_availability) from [Conf42 SRE 2025](https://www.conf42.com/sre2025).

[Watch the talk on YouTube](https://youtu.be/bWedF6CLCaQ).

## Watch the talk

[Ensuring High Availability and Low Latency in Distributed Systems Using Kubernetes](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Nikhil_Kassetty_ensuring_high_availability) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

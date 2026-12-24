# Observability's next decade runs on data, context and AI agents

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/devops2025/observability-equation-data-context-intelligence

In short: Shyam Sreevalsan of Netdata at Conf42 DevOps 2025 proposes a new observability equation of data, context and intelligence, and argues for decentralised stacks.

Metrics, logs and traces were the answer for a decade; Shyam Sreevalsan thinks they are now just the first term. At Conf42 DevOps 2025, Netdata's VP of strategy, partnerships and product proposed a new observability equation, data plus context plus intelligence, and argued that the next ten years will reward stacks that collect everything at per-second resolution, attach business meaning to it, and let AI agents act on it.

Shyam says early on that this isn't a Netdata pitch, though he does explain some of Netdata's design decisions along the way. It's a talk about direction, so expect forecasts, not benchmarks.

## Too little, too complex, too expensive

His diagnosis of today sorts the pain into three overlapping buckets. Too little observability: a few dashboards that give false confidence, and sampling intervals so coarse that micro-spikes vanish. Too complex: the Prometheus and Grafana stack that was easy for the MVP and became a part-time job once services multiplied across on-prem and multiple clouds. Too expensive: powerful commercial platforms that startups can't afford, which pushes them back into one of the first two buckets.

## Context is the term most stacks skip

Data is the foundation, and Shyam's rules for it are blunt: collect everything and filter later, sample as often as you can, reject limits that come from the tool rather than your workload, and keep history as long as it's meaningful. Per-second data catches what ten- or sixty-second sampling hides, and it gives machine learning dense enough patterns to learn from.

Context is the part most stacks under-invest in. A CPU at 90 percent means one thing if it's normal for that component and another if it's never happened before. Shyam's layers of metadata include business context (revenue impact, SLOs), operational context (deployments, config changes, dependencies) and environmental context, like a third-party outage announced on someone else's status page. His before-and-after is the clearest slide: a raw CPU threshold alert versus a story that a revenue-critical service is seeing an anomalous slowdown during peak shopping hours, probably because of a recent deployment. Netdata's own move here is running anomaly detection on every metric it collects, not as an option.

## Agents with a job description

Intelligence means AI, and Shyam expects specialised agents rather than one big chatbot: reasoning agents for causal analysis across services, memory-augmented agents for matching historical patterns (you can't fit all your telemetry into a context window), planning agents for capacity and cost, and RAG-enabled agents that read your runbooks and Jira and execute playbooks. His example workflow: an agent detects a memory leak, runs git blame to find the commit, rolls it back and adjusts autoscaling, and you get a report. He suggests a new KPI to match: the percentage of routine incidents resolved without a human.

## Why centralised storage breaks first

The architecture argument is Netdata's thesis, stated plainly. Modern systems are distributed, so why force observability into one central data lake? Centralisation brings a single point of failure, egress and storage bills that climb with data volume, access control and data sovereignty headaches, and query performance that degrades at scale until you start throwing data away. Distributed storage with queries that fetch in real time avoids that, and keeps processing close to where a metric originates, where its context is.

## Who should watch

Observability owners planning the next platform choice, and SREs wondering which skills to build. Shyam's list for individuals: causal analysis, policy-as-code and security-as-code, multi-cloud and edge, and learning where AI agents fail. He sums it up with a prediction of his own: future SREs managing a hundred times more services with ten times less manual intervention.

## Related Conf42 talks

- Costa Tsaousis's [Practical AI with Machine Learning for Observability in Netdata](https://www.conf42.com/Cloud_Native_2024_Costa_Tsaousis_practical_ai_machine) shows the per-metric anomaly detection idea in practice.
- Nocnica Mellifera's [Open Source Observability with OpenTelemetry](https://www.conf42.com/DevOps_2023_Nocnica_Mellifera_open_source_observability_opentelemetry) covers the open standards side of the data layer.
- Indika Wimalasuriya's [Observability Maturity Model for AWS – From Reactive to Autonomous](https://www.conf42.com/Cloud_Native_2024_Indika_Wimalasuriya_observability_maturity_model) charts the same path towards autonomy.

[Watch Shyam Sreevalsan's talk](https://www.conf42.com/DevOps_2025_Shyam_Sreevalsan_observability_future_years)

[Watch the talk on YouTube](https://youtu.be/8G1DBRCPces).

## Watch the talk

[The future of Observability - the next 10 years](https://www.conf42.com/DevOps_2025_Shyam_Sreevalsan_observability_future_years) at Conf42 DevOps 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

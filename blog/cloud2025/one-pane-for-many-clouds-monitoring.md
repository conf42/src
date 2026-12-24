# One monitoring view for AWS, Azure, GCP and the private cloud

Conf42 Blog, 2026-12-05. https://www.conf42.com/blog/cloud2025/one-pane-for-many-clouds-monitoring

In short: SRE Arun Pandiyan Perumal at Conf42 Cloud Native 2025 on a reference architecture for unified multi-cloud monitoring and the tools to build it.

Every cloud provider ships its own monitoring, which is great until you run on three of them and your incident timeline lives in three tabs. At Conf42 Cloud Native 2025, Arun Pandiyan Perumal, a site reliability engineer, laid out what a unified multi-cloud monitoring system needs: a layered reference architecture, a sober comparison of open source and SaaS tooling, and the practices that stop it turning into a fourth silo.

## Multi-cloud breaks monitoring in four places

Arun starts with the operational bill that arrives with multi-cloud. Data silos, because each provider's logging and metrics stack only sees itself. Latency and performance bottlenecks when you gather real-time data from globally dispersed networks. Compliance and security gaps, since every provider has different controls and defaults, so enforcing one policy everywhere is harder than it sounds. And cost: log and metric volume grows every day, and storing and analysing it gets expensive.

The case for unifying is mostly about mean time to resolve. When logs, metrics and events sit in one place, the on-call engineer spends the incident fixing things instead of correlating timestamps across consoles.

## A reference architecture in six layers

The most reusable part of the talk is the sample architecture:

- **Data collection** from AWS, Azure, Google Cloud and private clouds.
- **Monitoring agents** deployed in each environment, agent-based or agentless.
- **Aggregation**, split into log collectors, metrics aggregators that normalise performance data, and event stream processors for real-time streams.
- **Centralized monitoring and analytics**, which correlates the signal types and looks for anomalies and patterns.
- **Observability and alerting**, with dashboards and alerts on anomalies, breaches and failures.
- **Incident management**, where alerts feed the ITSM and ticketing tools.

Nothing exotic, and that's the point: each layer has one job, so you can swap a tool without redesigning the rest. He pairs it with five core components (collection, processing and correlation, visualization, automated remediation, and security monitoring), where the remediation layer runs playbooks or self-healing when thresholds trip.

## Open source vs SaaS, without the sales pitch

Arun compares Prometheus, Grafana, Jaeger and OpenTelemetry with SaaS platforms such as Datadog, New Relic, Grafana Cloud, Dynatrace and Splunk. Open source means manual setup and maintenance and scaling that needs capacity planning, but no licence; the cost moves into infrastructure, storage and people. SaaS deploys quickly and scales elastically, with the vendor doing capacity planning, but the subscription grows with ingestion and storage. Pick your poison knowingly.

## Practices that keep it unified

His best practices read like a checklist for a design review: define a centralized observability strategy first; collect telemetry across infrastructure, application and network layers; normalise formats so metrics, logs and traces from different clouds can be correlated; prefer a vendor-agnostic platform to avoid lock-in; and embed observability into CI/CD so critical deployments are watched as they ship.

He closes on trends: AI-driven anomaly detection, observability for serverless and edge workloads, eBPF for kernel-level visibility on Linux, shift-left observability for DevOps and SRE teams, and security folded into the observability pipeline.

## Who should watch

Platform and SRE teams that inherited a second or third cloud through an acquisition or a "best tool for the job" decision, and architects sketching a monitoring platform for the first time. It's an architecture overview, not a tool demo, so it pairs well with something hands-on.

## Related Conf42 talks

- [Siri Varma Vegiraju on simplifying multi-cloud observability](https://www.conf42.com/Kube_Native_2024_Siri_Varma_Vegiraju_multicloud_observability_simplification), the same problem from a Kubernetes angle.
- [Bruno Ferreira on the OpenTelemetry Collector](https://www.conf42.com/DevOps_2024_Bruno_Ferreira_observability_opentelemetry_collector), a practical take on the aggregation layer.
- [Alejandro Mercado on Kubernetes observability with eBPF](https://www.conf42.com/Kube_Native_2025_Alejandro_Mercado_observability_kubernetes_ebpf), one of the trends Arun flags, in practice.

[Watch Arun Pandiyan Perumal's talk](https://www.conf42.com/Cloud_Native_2025_Arun_Pandiyan_Perumal_monitoring_multicloud_observability)

[Watch the talk on YouTube](https://youtu.be/naWe9a3loWk).

## Watch the talk

[Unified Multi-Cloud Monitoring: Achieving Seamless Observability Across Cloud Providers](https://www.conf42.com/Cloud_Native_2025_Arun_Pandiyan_Perumal_monitoring_multicloud_observability) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

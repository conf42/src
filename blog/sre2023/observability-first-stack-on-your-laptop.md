# Observability is the SRE muscle you build with cAdvisor and Grafana

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/sre2023/observability-first-stack-on-your-laptop

In short: Jhonnatan Gil Chaves (Globant) at Conf42 Site Reliability Engineering 2023 on observability as the core of SRE, from DORA metrics to a Prometheus demo

When a request fails, the ticket bounces from ops to the developers, who reply that it works on their machine, while the actual culprit is a firewall rule somebody changed yesterday. At Conf42 Site Reliability Engineering 2023, Jhonnatan Gil Chaves, DevOps Engineer at Globant, made the case that observability is what ends that ping-pong, and then built a small local stack with cAdvisor, Prometheus and Grafana to show where to start.

This is an introductory talk: a tour of the concepts followed by a hands-on Docker demo. If you already run OpenTelemetry in production, it is a refresher; if your team is still debating whether it needs observability at all, it is a useful one.

## Where does observability sit in SRE?

Gil Chaves starts from the CNCF glossary definition of site reliability engineering and its contrast with DevOps: "While DevOps focuses on getting code to production, SRE ensures that code running in production works properly." DevOps gets you to push code to dev, staging and production easily. What happens after the deploy is the SRE question, and most of the answer is performance monitoring, alerting, debugging and troubleshooting.

He then brings in the DORA metrics as the way to locate your team: deployment frequency, lead time for changes, time to restore service and change failure rate. His warning is about the measuring, not the metrics. To compute them you have to connect the repository, the commit conventions, the requirements tool (Jira, Confluence or whatever you use) and the incident history. That plumbing is the hard part, and doing it tends to expose how many of a company's process definitions only exist on paper.

## How is observability different from APM?

He treats observability as a property of the system: the degree to which it generates actionable insights from its external outputs. APM shows you what is happening inside components; observability adds alerting and, eventually, automated remediation for alerts you have learned to recognise. It also has a selling point for managers and security teams: give a team a dashboard and it can see how its application behaves in production without access to the infrastructure or the code.

The golden triangle is the familiar three signals:

- **Logs**: unstructured, text-based records of events, good for troubleshooting and spotting trends.
- **Metrics**: structured numbers aggregated over time, good for anomalies and performance targets.
- **Traces**: the path of a request between services, with timing and context.

Traces are where he places the real effort. "That is the biggest challenge here because you need to instrument your application," Jhonnatan Gil Chaves said at Conf42 Site Reliability Engineering 2023. That means a conversation with developers and architects about frameworks and patterns, not a toggle in a console. For tracing he points to OpenTelemetry, which he describes as the second most active CNCF community after Kubernetes.

## What does the demo build?

The demo runs on Docker and comes with a repeated disclaimer: it is for a local proof of concept, not production. The steps:

1. **cAdvisor** first, which collects container metrics from the Docker host and exposes them.
2. **Prometheus**, started with a mounted config that scrapes cAdvisor at your machine's internal IP; the targets page shows both endpoints.
3. **Grafana** on port 3000 (admin/admin, the default you should change anywhere but a laptop), with Prometheus added as a data source on port 9090.
4. Two community dashboards imported by ID, giving two views of the same Docker metrics.

He finishes by opening Grafana alerting: rules for the behaviour you care about, and contact points that route to Alertmanager, email, Discord, Slack, Telegram, PagerDuty, Kafka or a custom webhook payload.

## What is the takeaway for a team?

His closing advice is less about tools than direction. Observability has to be tied to business value and the organisation's goals, not built because a stack exists. Invest in the right tools, prioritise data quality, and keep the approach collaborative and data driven. The CNCF's observability catalogue lists more tools than anyone could evaluate, so pick based on the team's expertise.

## Who should watch

Engineers moving from DevOps work into SRE, and teams that want a first Prometheus and Grafana setup running in an afternoon. The transcript is rough in places and the talk leans on definitions, so experienced observability folks can skip to the demo.

## Related Conf42 talks

- Michael McAllister on [the four golden signals](https://www.conf42.com/Site_Reliability_Engineering_2022_Michael_McAllister_four_golden_signals_monitoring_health_service) at Conf42 SRE 2022.
- Samuel Arogbonlo on [logs and metrics with Prometheus](https://www.conf42.com/Site_Reliability_Engineering_2022_Samuel_Arogbonlo_logmetrics_prometheus) at Conf42 SRE 2022.
- Zameer Fouzan on [OpenTelemetry tracing for beginners](https://www.conf42.com/Observability_2024_Zameer_Fouzan_opentelemetry_beginners_tracing) at Conf42 Observability 2024.

[Watch Jhonnatan Gil Chaves's talk](https://www.conf42.com/Site_Reliability_Engineering_2023_Jhonnatan_Gil_Chaves_observability_strongest_muscle)

[Watch the talk on YouTube](https://youtu.be/lbT9aA0aLBo).

## Watch the talk

[Observability: one of the strongest muscles for SRE](https://www.conf42.com/Site_Reliability_Engineering_2023_Jhonnatan_Gil_Chaves_observability_strongest_muscle) at Conf42 Site Reliability Engineering 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

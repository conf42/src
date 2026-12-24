# An observability platform is a pipeline, and AIOps is its last stage

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/obs2023/observability-platform-from-telemetry-to-aiops

In short: Sameer Paradkar (Eviden) at Conf42 Observability 2023 on building an enterprise observability platform, from OpenTelemetry signals to AIOps.

Monitoring tells you what broke and when; observability is supposed to tell you why and how, ideally before the customer notices. Sameer Paradkar, IT architect at Eviden, an Atos business, used his Conf42 Observability 2023 talk to lay out what an enterprise-scale observability platform is made of: the telemetry it ingests, the pipeline that turns it into insight, the KPIs it moves, the tooling options, and AIOps as the stage after it.

This is an architect's overview for large estates, not a hands-on build. Expect reference architectures and comparison tables rather than code.

## Why bother beyond monitoring?

His opening argument is commercial. Unavailable or slow systems cost revenue, and users are impatient: if a page takes more than two or three seconds to load, he said, "the users would just run away from the portal." In an estate of application servers, databases, load balancers, network gear, IAM, integration and data warehouses, on premises and in the cloud, nobody can track the full stack by hand. The platform's job is to find the needle in the haystack and give one pane of glass over all of it.

He contrasts the two approaches column by column: monitoring is reactive, situational, speculative and built on data silos and sampling; observability is proactive, predictive, data-driven, keeps data in one place and instruments everything. Monitoring handles known unknowns, observability is meant for the unknown unknowns. His deck cites a Gartner prediction that by 2024, 30% of enterprises running distributed architectures would adopt observability techniques, up from less than 10% in 2020.

## The three signals, OpenTelemetry style

The foundation is the OpenTelemetry framework driven by the CNCF, which he describes as the set of practices ISVs, open source tools and hyperscalers all have to align with. Metrics are numeric values over time (CPU, memory, network bandwidth). Logs are timestamped records of events, call stacks included. Traces follow a user request end to end across nodes and services. Everything else, from user experience to KPIs, is derived from these three.

## What does the platform actually look like?

Paradkar's reference architecture is a funnel in four stages:

1. **Ingestion and collection** of logs, APM data, metrics, uptime and user experience data.
2. **Aggregation and processing**: raw data, then cleansed, then aggregated.
3. **Analysis**, where machine learning looks for anomalies, patterns and root causes.
4. **Alerts and dashboards** for the ops and SRE teams.

Alongside sits self-healing infrastructure: rules and policies that roll out a fix without the service desk or level 1 and 2 support getting involved. His logical architecture adds synthetic data to the list, six data types in all, and he notes the volumes run into terabytes and petabytes. His conclusion: "I think there is no way but to leverage automation."

## Which KPIs does it move?

He maps the platform to the non-functional numbers leadership cares about: customer experience, MTTR (down), MTBF (up), reliability and availability against your target nines, performance and scalability. Many tools ship templates for these KPIs, so you customise rather than build from scratch.

## Open source, hyperscaler or ISV?

The tooling comparison is the most reusable part of the talk. For each stage his deck lines up three options:

- **Open source hybrid**: Logstash for logging, Prometheus for application monitoring, Jaeger for tracing, Nagios for infrastructure, JavaMelody or Apache SkyWalking for user experience, Elasticsearch to analyse and Kibana to visualise.
- **Open source ELK**: Logstash with Filebeat and Metricbeat across the collection stages, then Elasticsearch and Kibana.
- **Azure native**: Azure Monitor, Application Insights, Log Analytics and Power BI. On the ISV side: Dynatrace, AppDynamics and New Relic.

His advice is to decide case by case: more focused, concrete products bring more features, and the right mix depends on your requirements.

## AIOps as the next maturity stage

The close frames AIOps as stage two: observability plus ITSM plus automation, observe, engage and act, heading towards autonomous operations. His deck includes an automated cloud remediation example where problem-to-fix time drops from 60 minutes of triage and developer remediation to 9 seconds with auto-ticketing and automated remediation, a claimed reduction of up to 99% in incident response time.

## Who should watch

Architects and engineering managers planning an observability platform for a large, mixed estate who want a vocabulary and a checklist. Engineers already running OpenTelemetry in production will find it high level.

## Related Conf42 talks

- Nicolas Frankel on [OpenTelemetry tracing](https://www.conf42.com/DevOps_2023_Nicolas_Frankel_opentelemetry_tracing).
- Yosef Arbiv on [OpenTelemetry at Epsagon](https://www.conf42.com/Cloud_Native_2022_Yosef_Arbiv_opentelemetry_epsagon).
- Michele Dodic on [chaos experiments under the lens of AIOps](https://www.conf42.com/Chaos_Engineering_2022_Michele_Dodic_chaos_experiments_under_the_lens_of_aiops).

[Watch Sameer Paradkar's talk](https://www.conf42.com/Observability_2023_Sameer_Paradkar_beyond_monitoring)

[Watch the talk on YouTube](https://youtu.be/Muj_xY3So28).

## Watch the talk

[Beyond Monitoring: The Rise of Observability Platform](https://www.conf42.com/Observability_2023_Sameer_Paradkar_beyond_monitoring) at Conf42 Observability 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

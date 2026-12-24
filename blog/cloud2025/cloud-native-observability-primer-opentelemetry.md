# Cloud-native observability, the short version, and why OpenTelemetry won

Conf42 Blog, 2026-12-05. https://www.conf42.com/blog/cloud2025/cloud-native-observability-primer-opentelemetry

In short: Sai Prakash Narasingu of ServiceNow at Conf42 Cloud Native 2025 gives a primer on metrics, logs and traces, the open-source stack, and OpenTelemetry.

Before OpenTelemetry, picking an observability vendor meant picking their agent, their schema and their backend, and leaving was a migration project. At Conf42 Cloud Native 2025, Sai Prakash Narasingu, Senior Staff Engineer for Cloud Observability at ServiceNow, gives a compact primer on cloud-native observability: the three signals, the open-source tools most teams end up with, and why an open standard changed the economics of switching.

The talk is listed as "Resilience: Harnessing Chaos Engineering to Build Robust Systems". The session as recorded is about cloud-native observability rather than chaos engineering, and it works as a first map of the field.

## Three signals, one purpose

Sai starts from the textbook definition, observability as the ability to measure a system's internal state from its outputs, and makes it concrete. Metrics tell you how a system is performing. Logs are the running record of what it's doing. Traces show the flow of a request through the topology: where it came in and where it went.

Why it matters more in cloud-native systems is the usual microservices story told well. Services accumulate APIs and dependencies, and once a request crosses a dozen of them, finding the slow one without traces is guesswork. He ties observability to four outcomes: real-time monitoring, faster issue resolution, better autoscaling decisions (scale up under sustained load, ramp down when utilisation drops), and shorter mean time to identify and resolve problems.

## The open-source stack most teams converge on

The tools section is a quick tour of the default toolkit:

- **Prometheus** scrapes and stores metrics and handles monitoring on top of them.
- **Grafana** visualises metrics from backends such as Prometheus or InfluxDB, with a large plugin ecosystem and alerting on thresholds.
- **OpenTelemetry** standardises how telemetry is collected and how it's reported to a backend, including trace context across tiers.
- **Jaeger** is a common tracing backend for OpenTelemetry data, stitching spans from many services into an end-to-end picture with dependencies.
- **Elastic Stack** covers log aggregation and analytics.

The OpenTelemetry part is the sharpest bit of the talk. He describes the pre-standard world where every vendor shipped its own API and agent with a vendor-specific schema, and once an organisation adopted one, "They're pretty much married to that vendor". A shared collection and reporting standard is what makes vendor portability possible.

## Real-world use and the bill that follows

He cites three public examples: Netflix using OpenTelemetry for distributed tracing across its microservices, Uber using Jaeger for end-to-end transaction monitoring, and Airbnb using Prometheus and Grafana for real-time performance monitoring.

The challenges are honest ones. Telemetry volume grows every year, and cost grows with it. And while collection is now standardised, visualisation isn't: each cloud presents data and metrics its own way. His best practices are correspondingly simple: use the open standard, build Grafana dashboards, automate anomaly detection on metric trends, and keep the whole setup friendly to CI/CD and frequent releases.

## What comes next

He closes with three trends: AI-driven anomaly detection, which most observability vendors are now focused on; wider use of eBPF for deeper observability; and tighter integration between observability and security tooling, an area where visibility is still restricted.

## Who should watch

Developers and new platform or SRE hires who need the vocabulary and the open-source toolkit of observability in one sitting. Experienced observability engineers won't find new techniques here, and anyone looking for chaos engineering experiments should pick another session.

## Related Conf42 talks

- [OpenTelemetry or OpenTeleMessy? Solving Observability Problems While Creating New Ones](https://www.conf42.com/Observability_2025_Narendra_Reddy_Sanikommu_opentelemetry_messy_problems) by Narendra Reddy Sanikommu at Conf42 Observability 2025.
- [Building Observability into Cloud-Native Applications](https://www.conf42.com/Cloud_Native_2025_Muhammad_Ahmad_Saeed_observability_application_visibility) by Muhammad Ahmad Saeed at Conf42 Cloud Native 2025.
- [Observability as a Platform Contract: Zero-Code Instrumentation and CI/CD-Enforced SLOs](https://www.conf42.com/DevOps_2026_Sumit_Kaul_slos_instrumentation_observability) by Sumit Kaul at Conf42 DevOps 2026.

[Watch Sai Prakash Narasingu's talk](https://www.conf42.com/Cloud_Native_2025_Sai_Prakash_Narasingu_chaos_engineering_system_resilience) from [Conf42 Cloud Native 2025](https://www.conf42.com/cloud2025).

[Watch the talk on YouTube](https://youtu.be/p7guJnLFKys).

## Watch the talk

[Resilience: Harnessing Chaos Engineering to Build Robust Systems](https://www.conf42.com/Cloud_Native_2025_Sai_Prakash_Narasingu_chaos_engineering_system_resilience) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

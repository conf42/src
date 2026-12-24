# Observability 2.0 means one telemetry lake, not five tools

Conf42 Blog, 2026-12-02. https://www.conf42.com/blog/sre2025/unified-observability-opentelemetry-grafana-lgtm

In short: Sivasubramanian Bagavathiappan of GuhaTek at Conf42 SRE 2025 on unified observability with OpenTelemetry, a telemetry data lake and the Grafana LGTM stack.

If finding the cause of an incident means opening a metrics tool, a tracing tool and a log search side by side and lining up timestamps by eye, you're doing the correlation that your platform should do. At Conf42 SRE 2025, Sivasubramanian Bagavathiappan, SRE leader and co-founder of GuhaTek, which offers SRE as a service, laid out a path from siloed monitoring to a single source of truth built on OpenTelemetry and the Grafana stack.

It's an architecture talk with a clear reference design. Good for teams planning a consolidation, less so for those who want a live demo.

## Observability 1.0 had the signals, not the connections

Siva first lists what the classic era already collected: metrics as time series, traces for call-tree views of latency and errors, logs, profiling (now viable in production with continuous profiling via eBPF), real user monitoring and APM runtime views such as JVM heap or goroutine counts.

The problem is the shape. Each signal came from its own tool and agent, analysis was reactive and after the fact, and correlation was manual. Miss instrumenting one layer and that component becomes a black box during the next incident.

## What 2.0 adds

The upgrade is context and structure:

- **Traces with context**: parent-child relationships and business attributes, so you can pull the trace for one user's order.
- **Events**: structured key-value records of critical changes, replacing unstructured logs for correlation.
- **User experience monitoring**: frame render times, app start time, crashes.
- **Data stream visibility** for Kafka-heavy and IoT systems.
- **Business metrics** such as conversion rates and checkout drop-offs.
- **Composite alarms** that combine failing layers into one alert and cut alert noise.

His observability funnel ties these together. Infrastructure at the bottom, then data stores, middleware and connectors (circuit breakers, retries), APIs with golden signals, customer journeys, and business outcomes at the top. When the business number drops, you trace it down to a technical layer.

## The reference architecture

Instrumented systems send signals to a collector, which feeds a data pipeline that adds context such as cluster name, masks PII and converts formats. Everything lands in an enterprise telemetry data lake, the single source of truth for metrics, traces, logs, events, profiles and front-end data. From there you get one view, composite alerts, synthetics, SLO tracking, and a clean dataset for ML models.

## OpenTelemetry in, Grafana out

OpenTelemetry provides the vendor-neutral standard, with auto-instrumentation for common languages such as Go, Java and Python that captures HTTP and gRPC calls with a few lines of configuration. Business metrics and custom spans still need SDK code. Collectors process and forward the data, and custom attributes like an order ID let you filter traces down to one customer.

Grafana handles visualisation, with prebuilt JSON dashboards for Kafka, Kubernetes and Linux. The full stack he describes is the LGTM set: Loki for logs, Grafana, Tempo for traces and Mimir for metrics, with Pyroscope for continuous profiling and collection via Prometheus exporters, OpenTelemetry and Fluent Bit. On top: service maps from traces, alerting, on-call, incident tracking, SLOs, and load and browser testing. If you'd rather not run the storage yourself, the collection layer can ship to commercial backends.

Alerting closes the loop. Composite, rule-based alerts across data sources trigger webhooks into workflows that walk service maps and knowledge graphs for automated root cause analysis.

## Who should watch

Teams paying for several monitoring tools that don't talk to each other, and anyone designing a telemetry pipeline on open standards. Experienced Grafana operators will know the stack; the funnel idea is the part to borrow.

## Related Conf42 talks

- [Nočnica Mellifera on open source observability with OpenTelemetry](https://www.conf42.com/DevOps_2023_Nocnica_Mellifera_open_source_observability_opentelemetry).
- [Dave McAllister on adding OpenTelemetry to production apps](https://www.conf42.com/Site_Reliability_Engineering_2022_Dave_McAllister_opentelemetry_production_apps).
- [Shahar Azulay on true Kubernetes observability with eBPF](https://www.conf42.com/Cloud_Native_2023_Shahar_Azulay_kubernetes_observability_ebpf).

[Watch Sivasubramanian Bagavathiappan's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Sivasubramanian_Bagavathiappan_unified_observability_single) from [Conf42 SRE 2025](https://www.conf42.com/sre2025).

[Watch the talk on YouTube](https://youtu.be/Ua9TWPnVsGE).

## Watch the talk

[Unified Observability-A Single Pane of Glass and Single Source of truth](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Sivasubramanian_Bagavathiappan_unified_observability_single) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

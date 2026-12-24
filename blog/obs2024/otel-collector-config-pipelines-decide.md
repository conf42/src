# An OpenTelemetry Collector component does nothing until a pipeline names it

Conf42 Blog, 2026-12-13. https://www.conf42.com/blog/obs2024/otel-collector-config-pipelines-decide

In short: Steve Flanders and Curtis Robert (Splunk) at Conf42 Observability 2024 on configuring the OpenTelemetry Collector, from host metrics to the OTel demo

The OpenTelemetry Collector's YAML looks friendly until you add a processor and nothing changes. At Conf42 Observability 2024, Steve Flanders, Engineering Leader at Splunk, and Curtis Robert, Software Engineer at Splunk and an approver on the Collector's contrib repository, explain how Collector configuration actually works, then build one live from an empty file to a filtered Prometheus feed, and finish on the full OpenTelemetry demo in Kubernetes.

Steve has been on OpenCensus and OpenTelemetry since the start and was writing a book on the project at the time; Curtis does the typing, typos included, which makes the demo more useful, not less.

## What is the Collector, and where does it run?

A single Go binary that ingests, processes and exports traces, metrics and logs. Two placements are common. As an agent, a sidecar or a Kubernetes DaemonSet, one per host, it takes buffering and retry work off the application. As a gateway, a clustered standalone tier, it aggregates and filters; tail-based sampling or a one-off scrape of the Kubernetes API belong there. Instrumentation can send to an agent, the agent to a gateway, the gateway to one or more backends, or you can skip the Collector entirely.

Distributions matter more than people expect. Core (`opentelemetry-collector`) holds what a pure OpenTelemetry setup needs, OTLP in and out. Contrib (`opentelemetry-collector-contrib`) holds the vendor and community receivers, processors and exporters. There is a Kubernetes distribution with a Helm chart and an operator, and a builder for custom distributions, which Steve recommends for mature production setups that want a smaller attack surface.

## How is configuration put together?

Components come in five types: receivers (push or pull), processors, exporters, extensions such as health checks, authentication and service discovery, and the newer connectors, which act as an exporter in one pipeline and a receiver in another.

The key idea is that configuration takes two steps. You define and configure components at the top of the file, then you enable them in signal-specific service pipelines. Curtis put it plainly: "you can define as many components as you want, receivers, processors, exporters, connectors, but if they're not a pipeline, they will not be used."

Inside a pipeline, receiver and exporter order doesn't matter, but processor order does; whether you sample before you filter or filter before you sample is a business decision the YAML makes for you. A pipeline can receive OTLP and export Zipkin, which is what makes the Collector vendor-neutral. Docs for each component live in its README in the GitHub repos rather than on opentelemetry.io. You can also set config via command-line flags or environment variables expanded inside the YAML, and the OpenTelemetry Transformation Language (OTTL) was in development as a standard way to express transformations.

## The live build, step by step

Curtis starts with a binary from the releases page and a config of one receiver and one exporter: the host metrics receiver every 10 seconds with only the memory scraper (CPU and disk scrapers don't work on macOS), and the debug exporter at detailed verbosity. `system.memory.usage` appears with used, free and inactive data points.

Then he adds the resource detection processor with the system detector to stamp host name and OS type (first attempt: invalid key, the field is plural). Next a Prometheus exporter on localhost:8889 with resource-to-telemetry conversion turned on, so host attributes become labels; the metric shows up as `system_memory_usage_bytes` because Prometheus naming differs. Last, a filter processor drops data points where state is inactive, using the OpenTelemetry metric name, not the Prometheus one, since conversion happens in the exporter. After one more fix (inactive has to be a string), the inactive series stops in Prometheus.

## What does the OpenTelemetry demo show?

The official demo is a shop of microservices in .NET, Go, Java, JavaScript, Python and more, deployed to Kubernetes with Prometheus, Grafana, Jaeger and OpenSearch behind the Collector. Curtis uses OTelBin to visualize the Collector config, then follows the traces pipeline into the spanmetrics connector, which turns spans into request count, error count and duration metrics that feed the metrics pipeline. After buying a few telescopes, Jaeger shows the checkout path across services written in different languages in one uniform view, and Grafana has dashboards for logs, the spanmetrics output and the Collector's own throughput and memory.

## Who should watch

Anyone who has copy-pasted a Collector config and hoped. If you are about to run the Collector in production, the agent-versus-gateway and distribution sections are worth the time alone.

## Related Conf42 talks

- Zameer Fouzan's [OpenTelemetry 101](https://www.conf42.com/Observability_2024_Zameer_Fouzan_opentelemetry_beginners_tracing) at the same event, the application side of the same pipeline.
- Narendra Reddy Sanikommu on [OpenTelemetry and messy problems](https://www.conf42.com/Observability_2025_Narendra_Reddy_Sanikommu_opentelemetry_messy_problems) at Conf42 Observability 2025.
- Michael Levan on [Kubernetes monitoring and observability](https://www.conf42.com/Observability_2024_Michael_Levan_kubernetes_monitoring_observability).

[Watch Steve Flanders and Curtis Robert's talk](https://www.conf42.com/Observability_2024_Steve_Flanders_Curtis_Robert_mastering_collector_configuration)

[Watch the talk on YouTube](https://youtu.be/2rlAUkSNxVE).

## Watch the talk

[Mastering OpenTelemetry Collector Configuration](https://www.conf42.com/Observability_2024_Steve_Flanders_Curtis_Robert_mastering_collector_configuration) at Conf42 Observability 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

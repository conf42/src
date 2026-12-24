# OpenTelemetry metrics into Prometheus, and every gotcha on the way

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/devops2024/otel-metrics-meet-prometheus-gotchas

In short: Prathamesh Sonpatki (Last9) at Conf42 DevOps 2024 on shipping OpenTelemetry metrics to Prometheus, from collector tricks to temporality and naming traps

OpenTelemetry has no storage backend, and Prometheus is the natural place to put its metrics, which is exactly where the friction starts. At Conf42 DevOps 2024, Prathamesh Sonpatki, Developer Evangelist at Last9, gave [a handbook-style tour of OpenTelemetry metrics](https://www.conf42.com/DevOps_2024_Prathamesh_Sonpatki_handbook_opentelemetry_metrics): how the data model differs from Prometheus, what the OpenTelemetry Collector can do before anything is stored, and the conversion traps between the two.

It's a reference talk, best watched with your collector config open in the next window. Last9 builds Levitate, a time series database that accepts both formats, and it gets a mention at either end; the middle is vendor-neutral.

## Why look at OpenTelemetry metrics at all?

He opens with the case for: OpenTelemetry is the second most popular CNCF project after Kubernetes, it brings vendor neutrality through a standard API and spec, and semantic conventions plus shared metadata promise correlation across metrics, logs and traces. The metrics project had three stated goals: connect metrics to the other signals, give OpenCensus users a migration path (you can still see OpenCensus in the design), and interoperate with existing standards such as Prometheus and StatsD.

Prometheus, for contrast: pull-based scraping of `/metrics`, the text exposition and OpenMetrics formats, float values, a label-based data model, and cumulative reporting. A counter that reads 1, 4, 7, 9 reports exactly that.

## The collector is where the work moves

The OpenTelemetry Collector sits between source and backend with receivers, processors and exporters. The Prometheus receiver is, in his words, a drop-in replacement for a Prometheus doing the scraping: paste your existing scrape config, service discovery included, into the collector config.

Processors are the interesting layer. Batch and memory limiter are the defaults, the latter refusing data and forcing GC when the collector nears its limits, so a metrics flood doesn't take it down. Beyond those you can redact, change attributes, and generate new metrics with arithmetic, such as pod CPU utilisation from pod CPU usage divided by the CPU limit. Transformation processors rename, drop and aggregate, which means high-cardinality series can be rolled up before they ever hit storage. "Your recording rules use cases probably will not be needed anymore because you can just create or transform the metrics in the collector itself," Prathamesh Sonpatki said at Conf42 DevOps 2024.

On the way out there are three options: let Prometheus scrape the collector's own `/metrics`, remote write to long-term storage, or use the then-experimental OTLP push into Prometheus.

## So why isn't it just plug and play?

Because the two models disagree in several places:

- **Metric types.** OpenTelemetry has counters, asynchronous counters, up-down counters (sync and async), gauges and histograms; Prometheus has counters, gauges, summaries, histograms and sparse histograms. One-to-one matches convert; the rest are not supported on the way to Prometheus.
- **Temporality.** Cumulative reports the running total, delta reports the change since last time (3 instead of 4 in his example). Cumulative needs client-side state; delta is stateless. Prometheus only does cumulative, while Datadog recommends delta for performance. The catch with delta: drop a sample and that data is gone, whereas with cumulative, rate and similar functions absorb the gap.
- **Naming.** OpenTelemetry uses dots and a mandatory unit, like `http.requests.duration` in milliseconds; Prometheus uses underscores and often puts the unit in the name, as in `http_requests_duration_milliseconds_count`. Receivers and exporters normalise names in both directions, but never convert units. And renamed metrics can quietly break dashboards built on the old names.
- **Out-of-order data.** OpenTelemetry pushes in batches, and Prometheus historically rejected out-of-order samples.

## What is Prometheus changing?

The roadmap he walks through: better out-of-order support, UTF-8 in metric and label names (which would end the dots-to-underscores dance), delta temporality support, handling OpenTelemetry resource attributes, storing metric metadata, and performance work. Some of it was slated for Prometheus 3.0, according to the dev summit discussion he cites.

## Who should watch

Teams already on Prometheus who are being nudged towards OpenTelemetry SDKs, and anyone who has watched a Grafana dashboard go blank after putting a collector in the path. The temporality and naming sections alone will save you an afternoon. If you want hands-on config, look elsewhere; this is the map, not the walkthrough.

## Related Conf42 talks

- Bruno Ferreira on [tail sampling with the OpenTelemetry Collector](https://www.conf42.com/DevOps_2024_Bruno_Ferreira_observability_opentelemetry_collector), also at Conf42 DevOps 2024.
- Samuel Arogbonlo on [logs and metrics with Prometheus](https://www.conf42.com/Site_Reliability_Engineering_2022_Samuel_Arogbonlo_logmetrics_prometheus) at Conf42 SRE 2022.
- Nocnica Mellifera on [open source observability with OpenTelemetry](https://www.conf42.com/DevOps_2023_Nocnica_Mellifera_open_source_observability_opentelemetry) at Conf42 DevOps 2023.

[Watch the talk on YouTube](https://youtu.be/4k2WHfq_OF0).

## Watch the talk

[The Complete Handbook to OpenTelemetry Metrics](https://www.conf42.com/DevOps_2024_Prathamesh_Sonpatki_handbook_opentelemetry_metrics) at Conf42 DevOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

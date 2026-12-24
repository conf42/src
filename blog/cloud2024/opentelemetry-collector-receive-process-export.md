# The OpenTelemetry Collector stores nothing, so export it or lose it

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/cloud2024/opentelemetry-collector-receive-process-export

In short: Siddhant Khisty (SigLens) at Conf42 Cloud Native 2024 with a first tour of OpenTelemetry, from the three pillars to the collector pipeline

The OpenTelemetry Collector keeps none of your data. It receives, enriches and forwards, and if no exporter points at a backend, the telemetry is simply gone. Siddhant Khisty, Developer Advocate at SigLens, built his Conf42 Cloud Native 2024 talk around that pipeline: a first tour of observability's three pillars, why OpenTelemetry became the standard, and what a collector config actually does.

This is a beginner's talk and says so by its pace. If you have never written a collector YAML, it is a tidy twenty minutes.

## Why bother, if the server is fine?

He opens with the familiar 3am story: a server in your own data centre goes down, from a power failure or too much load, and the failure cascades into the applications and databases on top. Data goes missing, customers leave, the ops team gets a flood of calls and has no idea what is wrong, because nobody gave them any visibility into the box.

His analogy is the car you maintain yourself. Without the right tools you won't know a tyre is low until it's flat. Observability is the tyre gauge for servers, and it also helps you predict, not just debug: an e-commerce site that knows its daily spikes can provision ahead of them.

## What are the three pillars, briefly?

- **Logs**: timestamped records of events, such as a warning at 2:15am that nobody was awake to read, which is why they get shipped to a backend.
- **Metrics**: CPU and memory over time, HTTP requests accepted and dropped.
- **Traces**: function A calls B in 50 milliseconds, B calls C, and so on. Each hop is a span; the whole journey is the trace.

## Why did OpenTelemetry win?

Before it, there were around 14 or 15 competing observability standards, in his count. "If you come from the web development world, you know how much of a pain this can be, having multiple standards for the exact same thing," Siddhant Khisty said at Conf42 Cloud Native 2024. OpenTelemetry set out to unify them, absorbed most of them, and is now the de facto standard.

Developers instrument code with the OTel APIs and SDKs, or try auto-instrumentation, which he has seen working with Node.js and which covers a handful of languages. Ops people point it at infrastructure: system logs, memory and syscalls on a VM, or Kubernetes through the OpenTelemetry Operator, installable with a Helm chart.

## What does the collector actually do?

His example source is Argo CD, which already has built-in telemetry; you only tell it where the collector lives. Then the pipeline:

1. **Receiver** accepts whatever is sent, over gRPC or HTTP. In his sample config the HTTP receiver listens on localhost port 4318.
2. **Processor** adds context or reshapes data. A failed-deployment warning from Argo can be enriched with CPU and memory readings or a background batch job's details. His sample uses the batch processor.
3. **Exporter** sends the result, in OTLP format, to an observability backend. Almost every backend speaks OTLP now; he names Grafana, Loki and SigLens.

The `service.pipelines` section ties it together per signal: for traces, which receivers feed it, which processors run and in what order, which exporter ships it. Order matters; list the CPU enrichment before the batch step and that is the sequence the data takes.

To install, ops folks get two routes: Docker Compose on a plain VM, or Helm on Kubernetes. The Operator and its finer points are out of scope here.

## Who should watch?

Engineers new to observability who keep hearing OTel and want the moving parts named in order. People already running collectors in production will find nothing new. The closing pitch for SigLens as a backend is brief and clearly labelled.

## Related Conf42 talks

- Bruno Ferreira on [the OpenTelemetry Collector in depth](https://www.conf42.com/DevOps_2024_Bruno_Ferreira_observability_opentelemetry_collector).
- Nočnica Mellifera on [open source observability with OpenTelemetry](https://www.conf42.com/DevOps_2023_Nocnica_Mellifera_open_source_observability_opentelemetry).
- Siddhartha Khare on [tracing CI/CD pipelines with OpenTelemetry](https://www.conf42.com/Cloud_Native_2024_Siddhartha_Khare_tracing_triumph_o11y), also at Conf42 Cloud Native 2024.

[Watch Siddhant Khisty's talk](https://www.conf42.com/Cloud_Native_2024_Siddhant_Khisty_journeying_tales_telemetry)

[Watch the talk on YouTube](https://youtu.be/OKxdF1syG3g).

## Watch the talk

[Journeying through the Tales of Telemetry - A Dive into the OpenTelemetry Framework](https://www.conf42.com/Cloud_Native_2024_Siddhant_Khisty_journeying_tales_telemetry) at Conf42 Cloud Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

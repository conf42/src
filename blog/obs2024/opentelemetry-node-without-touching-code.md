# Instrumenting a Node.js service with OpenTelemetry without touching its code

Conf42 Blog, 2026-12-13. https://www.conf42.com/blog/obs2024/opentelemetry-node-without-touching-code

In short: Zameer Fouzan (New Relic) at Conf42 Observability 2024 on wiring traces, metrics and logs into a Koa app with a wrapper file and the OTel Collector

The fastest way to start with OpenTelemetry is to leave your application alone. At Conf42 Observability 2024, Zameer Fouzan, Senior Developer Relations Engineer at New Relic, instruments a small Node.js service built on Koa for traces, metrics and logs using a single wrapper file loaded before the app starts, then routes everything through the OpenTelemetry Collector to a backend, with the source code untouched.

It is billed as a 101 and it is one, but a hands-on one: you watch the spans, metric histograms and log records appear in the console and then in New Relic, which plays the backend in the demo.

## What is OpenTelemetry, briefly?

A CNCF project formed in 2019 by merging OpenTracing and OpenCensus. It is a specification first: language SDKs implement a common API for traces, metrics and logs, with shared semantic conventions so attributes look the same whether you instrument Java today or something else tomorrow. Data leaves over OTLP, on HTTP or gRPC, to whichever backend you choose. Zameer opens with the familiar standoff between developers and ops, updated for the container era: "Today I've even heard people complaining that it's my container is working fine, you're just not deploying my container correctly."

## How do you instrument without changing the app?

The OpenTelemetry recommendation for Node.js is a separate wrapper file that Node loads before `index.js`, so instrumentation is in place from the first line. Inside it:

- **Traces**: a tracer provider with a resource carrying the service name, a batch span processor (the recommended one, to keep export overhead down) pointing at a local Collector, and W3C trace context and baggage propagators so requests can be stitched across services. `getNodeAutoInstrumentations` patches HTTP and Koa; he switches off the file-system instrumentation as noise.
- **Metrics**: a meter provider with a periodic exporting reader. The default flush is 60 seconds; you can go down to one, but he warns that an aggressive meter burns CPU, so tune it.
- **Logs**: a logger provider with simple and batch processors and the Bunyan instrumentation, which patches the existing logger so every record gains trace ID, span ID and severity. A log hook adds custom attributes such as the service name.

Exporters default to localhost on 4317 (gRPC) or 4318 (HTTP), so with a local Collector there is very little to configure. Always set a service name; otherwise everything arrives as an unknown service.

## Where does it pay off?

The demo calls a weather endpoint that hits an instrumented service on AWS, which in turn calls OpenWeatherMap. The trace map shows every hop, including the uninstrumented external one, and which service is slow. A request with a bad parameter returns a 404, and both services show red on the error view.

The good part is the join. Because log records carry trace and span IDs, you go from a failed trace to its log lines without leaving the screen, or from an error log straight to its trace. That cycle, he says, is what stops the dev-versus-ops blame game. Automatic instrumentation gives sparse error detail for external calls; that is the moment to add manual spans and custom error messages where you now know you need them.

## What does the Collector add?

Receivers, processors and exporters, wired together in service pipelines in a YAML file. He adds a host metrics receiver for memory, file system and network data, attaches an environment attribute to logs in a processor, and shows that dropping an exporter from a pipeline still lets the Collector process the data. Run it in Docker with the `contrib` image, which carries most community receivers, processors and exporters, and open ports 4317 and 4318.

On sampling, head-based gives an overall statistical view, tail-based keeps the actionable traces and cuts Collector CPU and span volume noticeably, and probabilistic sampling at a fixed percentage is his suggested starting point for new projects before refining tail-based policies.

His closing warning is the one to tape to the monitor: "Just having a form of automatic instrumentation and collecting telemetry is not observability." Zameer said at Conf42 Observability 2024 that OpenTelemetry "helps engineers work based on data and not opinion."

## Who should watch

Node.js developers who have never instrumented a service, and anyone who wants to see logs-to-traces correlation actually work end to end. If you already run the Collector in production, the sampling section is the part worth skimming.

## Related Conf42 talks

- Steve Flanders and Curtis Robert on [mastering OpenTelemetry Collector configuration](https://www.conf42.com/Observability_2024_Steve_Flanders_Curtis_Robert_mastering_collector_configuration) at the same event.
- Justin Scherer and Justin Snyder on [RESTifying OpenTelemetry traces](https://www.conf42.com/Observability_2024_Justin_Scherer_Justin_Snyder_restifying_traces_tracing).
- Henrik Rexed on [event-driven observability with OpenTelemetry](https://www.conf42.com/Observability_2023_Henrik_Rexed_event_driven_observability_opentelemetry) at Conf42 Observability 2023.

[Watch Zameer Fouzan's talk](https://www.conf42.com/Observability_2024_Zameer_Fouzan_opentelemetry_beginners_tracing)

[Watch the talk on YouTube](https://youtu.be/awTp7rF_1PE).

## Watch the talk

[OpenTelemetry 101: A Beginner's Guide to Tracing, Metrics, and Logs on Observability](https://www.conf42.com/Observability_2024_Zameer_Fouzan_opentelemetry_beginners_tracing) at Conf42 Observability 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

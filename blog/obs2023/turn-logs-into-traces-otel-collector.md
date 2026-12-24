# Your app only writes logs? Teach the OTel Collector to emit traces

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/obs2023/turn-logs-into-traces-otel-collector

In short: Alberto Gastaldello and Andrea Caretta (Liquid Reply IT) at Conf42 Observability 2023 on patching an OTel Collector exporter to turn logs into trace spans

Some applications will never be instrumented: the vendor forbids agents, the code is closed, and all you get is a log stream. At Conf42 Observability 2023, Alberto Gastaldello and Andrea Caretta of Liquid Reply IT showed a way around that: if the logs already carry a trace ID, span ID and parent span ID, a modified OpenTelemetry Collector exporter can turn each log line into a real trace span and ship it to a tracing backend, next to the original log.

It's a short, focused talk: a quick tour of the pillars and OpenTelemetry, then the hack, then a demo.

## Why traces, and why OpenTelemetry?

Andrea opens with the theory. Observability is a property of the system, not something you install. "It's a system attribute, of course, not an activity or a tool," Andrea Caretta said at Conf42 Observability 2023. RED metrics (rate, errors, duration) describe the symptoms; USE metrics (utilization, saturation, errors) help with root cause; logs are the system's diary. Traces are the pillar that ties one user action to the last query it fired at the database, a cause-and-effect view of a single request rather than an aggregate.

They focus on traces for a practical reason: at the time of the talk, tracing was the only OpenTelemetry signal whose spec had reached stable. Andrea also points out that new enterprise software increasingly emits OpenTelemetry data out of the box, often because those vendors won't let anyone install a monitoring agent on their product.

## How does a trace hang together?

Alberto covers the plumbing every tracing newcomer needs: a trace is the request's full record, spans are its units, and the W3C Trace Context `traceparent` and `tracestate` headers carry the context between services. The trace ID names the whole tree, each span gets its own span ID, and the caller passes its ID on as the parent span ID.

The demo app is Sock Shop, with the orders, shipping, queue-master and carts services auto-instrumented by the OpenTelemetry Kubernetes operator. One checkout click produces the same trace in Dynatrace and in Grafana, which is the point of a standard data format: the backend stops mattering.

## The hack: crossing from the logs pipeline to traces

Collector pipelines are split by signal. Receivers, processors and exporters are wired per pillar in the YAML `service` section, and a trace stays a trace, a log stays a log. "What we found out breaks this model," Alberto Gastaldello said at Conf42 Observability 2023.

The team picked the exporter, the last point before data leaves the Collector, and built a version that reads the trace ID and span ID from a log record and writes them out as the key values of a span. The log still goes to Loki; the new span goes to Grafana Tempo and to Dynatrace. A broken end-to-end trace, with a gap where the log-only application sits, now has a properly formed span in the middle.

The sample input is an RFC 5424 syslog line with an `[opentelemetry trace_id=... span_id=... parent_span_id=...]` structured-data block, received by the Collector's syslog receiver on UDP. The config also shows the `transform` processor rewriting log attributes (setting severity, normalising `/user/{userId}/list/{listId}`-style routes) before export.

## Did it work?

In the demo they run their compiled Collector locally, and a Python script plays the uninstrumentable app, sending syslog events to it. In Grafana a Loki query finds the logs, and the Tempo integration jumps straight from a log to the trace with the same ID. Dynatrace shows the same trace under distributed traces.

The talk doesn't show the exporter's code or discuss upstreaming it, so treat it as a proof of concept and a pattern rather than a component you can download.

## Who should watch

Anyone stuck with a black-box application in the middle of an otherwise traced system, and anyone who wants a compact refresher on Collector receivers, processors and exporters. If your logs already carry trace context, this is a cheap way to get those hops back into your traces.

## Related Conf42 talks

- Bruno Ferreira on [observability with the OpenTelemetry Collector](https://www.conf42.com/DevOps_2024_Bruno_Ferreira_observability_opentelemetry_collector) at Conf42 DevOps 2024.
- Michael Haberman on [distributed tracing with OpenTelemetry](https://www.conf42.com/JavaScript_2021_Michael_Haberman_distributed_tracing_OpenTelemetry) at Conf42 JavaScript 2021.
- Henrik Rexed on [event-driven observability with OpenTelemetry](https://www.conf42.com/Observability_2023_Henrik_Rexed_event_driven_observability_opentelemetry) at the same event.

[Watch Alberto Gastaldello and Andrea Caretta's talk](https://www.conf42.com/Observability_2023_Alberto_Gastaldello_Andrea_Caretta_hacking_opentelemetry_manipulating_pillars)

[Watch the talk on YouTube](https://youtu.be/aKgOt3rG8lo).

## Watch the talk

[Hacking OpenTelemetry: manipulating the observability pillars](https://www.conf42.com/Observability_2023_Alberto_Gastaldello_Andrea_Caretta_hacking_opentelemetry_manipulating_pillars) at Conf42 Observability 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

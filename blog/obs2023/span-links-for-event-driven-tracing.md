# One giant trace or span links? Tracing event-driven systems with OTel

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/obs2023/span-links-for-event-driven-tracing

In short: Henrik Rexed (Dynatrace) at Conf42 Observability 2023 on tracing event-driven architectures with OpenTelemetry, and when span links beat one end-to-end trace

Propagate trace context through a message broker and you get exactly what you asked for: one end-to-end trace, minutes long, in which the publisher's work is a sliver too thin to see. At Conf42 Observability 2023, Henrik Rexed, Cloud Native Advocate at Dynatrace, walked through tracing an event-driven architecture with OpenTelemetry both ways, a single propagated trace versus separate traces joined with span links, and why choosing between them is a design decision, not a default.

Henrik brings 15+ years of performance engineering and runs the Is It Observable YouTube channel; the demo code is public in the isItObservable/tracing_eda GitHub repository.

## Why does he call observability an art?

The opening is a story about drawing a web server's health. In 1999, with top and nmon, all he had were points. Stored history plus CMDB metadata gave him lines, APM tools around 2010 added distributed traces and real user monitoring, and indexed logs around 2014 filled in a bit more. Even then, the picture never showed the surroundings. "Observability is not a science. Observability is like an art," Henrik Rexed said at Conf42 Observability 2023.

The art supplies are logs, events (Kubernetes, CI pipelines), metrics, traces and profiling, plus context: namespace, pod, version, region. His complaint is the common setup where Prometheus holds metrics, Jaeger holds traces and Elasticsearch holds logs, and nothing connects them. OpenTelemetry fixes the format, not the storage: the SDK is the guitar, the Collector the amplifier that adds effects and feeds as many backends as you like. At the time traces were stable in most languages, metrics nearly so, logs still under construction and continuous profiling only at the spec stage.

## The OTel tracing pieces that matter here

A compact refresher: auto-instrumentation covers Spring, Django and friends; a trace is a list of spans glued by a context holding the trace ID and span ID; the TracerProvider brings a span processor, sampler, exporter and resource (minimum: `service.name`); and a propagator injects the context on the way out and extracts it on the other side.

Sampling gets a warning worth remembering. With AlwaysOn, AlwaysOff, ParentBased, TraceIdRatioBased and the parent-based combinations, ratios multiply along a chain. In his five-service example (A at 50%, then 25%, 50%, 10%, 10%), 1,000 requests yield just one end-to-end trace that reaches service E.

## Option one: propagate the context through the broker

The demo runs a publisher and two consumers (one REST, one database) over a Solace pub/sub broker, next to the OpenTelemetry demo app, with Dynatrace as the backend. Because the messaging SDK didn't propagate context automatically, the publisher writes the trace ID and span ID into message properties, and each consumer reads them, rebuilds a span context and continues as a child.

It works: one trace shows the publisher and both consumers. It is also the minutes-long trace from the top of this post, and the publisher's few hundred milliseconds of work are impossible to optimise in it. Henrik's verdict on whether it's a useful trace: no.

## Option two: span links

A span link records a relationship between spans without making one the parent of the other. The publisher code doesn't change. The consumers still extract the context, but now start a new trace and attach a link to the publisher's span. The result is three short traces, one per service, and in Dynatrace a link on the consumer trace jumps back to the publisher trace. Now the bottleneck is obvious: the publisher spends most of its time connecting to the pub/sub broker.

## What do span links cost you?

Two things, and he's candid about both. The relationship is one-way in practice: from a consumer it's easy to find the publisher, but from the publisher you can't see how many consumers a message triggered. And sampling decisions are now made per trace, so you may keep the consumer trace and lose the publisher's, or the other way round. "That's why it's an art to do observability," Henrik Rexed said at Conf42 Observability 2023.

His takeaways: keep instrumentation vendor-agnostic (no vendor libraries or exporters), give metrics enough dimensions and logs enough context, add span attributes, and design the tracing approach around how your system actually behaves.

## Who should watch

Anyone instrumenting Kafka, Pulsar, Solace or any queue-based system who has stared at an unreadable mega-trace. Also a solid half-hour OpenTelemetry tracing refresher, sampling maths included.

## Related Conf42 talks

- Nicolas Fränkel on [OpenTelemetry tracing](https://www.conf42.com/DevOps_2023_Nicolas_Frankel_opentelemetry_tracing) at Conf42 DevOps 2023.
- Bogdan Sucaciu on [event-driven architectures with Apache Kafka](https://www.conf42.com/Enterprise_Software_2021_Bogdan_Sucaciu_event_driven_architectures_apache_kafka) at Conf42 Enterprise Software 2021.
- Alberto Gastaldello and Andrea Caretta on [hacking the OpenTelemetry Collector](https://www.conf42.com/Observability_2023_Alberto_Gastaldello_Andrea_Caretta_hacking_opentelemetry_manipulating_pillars) at the same event.

[Watch Henrik Rexed's talk](https://www.conf42.com/Observability_2023_Henrik_Rexed_event_driven_observability_opentelemetry)

[Watch the talk on YouTube](https://youtu.be/IhV04iRGbks).

## Watch the talk

[The Art of Event Driven Observability with OpenTelemetry](https://www.conf42.com/Observability_2023_Henrik_Rexed_event_driven_observability_opentelemetry) at Conf42 Observability 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

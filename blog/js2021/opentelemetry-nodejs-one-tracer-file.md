# Distributed tracing in Node.js starts with one tracer file

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/js2021/opentelemetry-nodejs-one-tracer-file

In short: Michael Haberman (Aspecto) at Conf42 JavaScript 2021 on how OpenTelemetry traces requests across Node.js services, and the one file you need to start

Logs tell you which line in service A threw; metrics tell you DB1 is running hot; neither tells you that service B and service C were both hammering service A when it happened. Michael Haberman, co-founder and CTO of Aspecto, used his Conf42 JavaScript 2021 talk, [Distributed tracing for Node.js using OpenTelemetry](https://www.conf42.com/JavaScript_2021_Michael_Haberman_distributed_tracing_OpenTelemetry), to show how traces fill that gap and how little code it takes to get them: a single tracer file per service.

It is a beginner-friendly introduction. You do not need deep Node.js experience; the focus is on what traces are, how context moves between services, and a short live demo with Jaeger.

## Why another signal when we have logs and metrics?

His scenario: an alert says service A cannot write to DB1. Logs send you to the throwing line, and you start the familiar game of walking back through files to see what led there. That works inside one process. Metrics might show high CPU or a traffic spike, which raises the next question: which endpoints in service A hit DB1, and is the traffic even HTTP, or a Kafka message? Two upstream producers, and you cannot tell which one caused it.

A trace is the story of one request across services: B called A, A queried DB1, in sequence or in parallel, with requests and responses attached. Haberman said at Conf42 JavaScript 2021: "We need logs, metrics and traces in order to understand how an incident occurs." The goal he names is lower MTTR: see the failing hop and what led to it, fix it faster.

## How does a trace survive the hop between services?

OpenTelemetry, a CNCF project and the standard way to collect traces (it also does metrics and logs, but traces are the most mature part), runs as an SDK inside each service. When service A calls service B, OpenTelemetry injects its context into the request headers, a breadcrumb saying A sent this call. Every action is a span; all spans of one request share a trace ID. A's span has no parent because it is the root; B reports its own span with A's span ID as the parent, and B's database query names B's span as its parent. The tracing backend rebuilds that parent-child tree into the timeline view.

## The demo: two services, one file each

The demo has an item service whose data endpoint calls a user service, which picks a random user from a mock list. Each service imports a tracer file with its service name, and that is the whole integration. The tracer file sets a Jaeger exporter (Jaeger visualises traces; run it locally, in production, or swap in a vendor backend), the service name so spans can be told apart, and the instrumentations to load. He uses only HTTP and Express, but there are instrumentations for Kafka, MongoDB, Redis, the AWS SDK and more.

Two tricks round it off:

- **Logs inside traces**: grab the active span and add an event with the random number picked, so the trace explains why that user came back.
- **Traces inside logs**: on an error, print the current trace ID in the log line, then paste it into Jaeger to see the whole request that failed. In production that means your log tool (Kibana, say) links to the right trace.

The code is in Aspecto's OpenTelemetry bootcamp repository on GitHub, whose first episode closely matches the demo.

## Who should watch

Node.js developers on a microservices team who still debug by grepping logs across services, and anyone who has heard of OpenTelemetry but never wired it up. If you already run tracing in production, this is a refresher.

## Related Conf42 talks

- Nicolas Frankel's [practical introduction to OpenTelemetry tracing](https://www.conf42.com/DevOps_2023_Nicolas_Frankel_opentelemetry_tracing) at Conf42 DevOps 2023.
- Roni Dover on [OpenTelemetry from code to prod](https://www.conf42.com/DevSecOps_2022_Roni_Dover_observant_developer_opentelemetry_from_code_to_prod) at Conf42 DevSecOps 2022.
- Shai Almog on [debugging Node.js in production with Lightrun](https://www.conf42.com/JavaScript_2021_Shai_Almog_Debug_NodeJS_Lightrun), from the same event.

[Watch Michael Haberman's talk](https://www.conf42.com/JavaScript_2021_Michael_Haberman_distributed_tracing_OpenTelemetry)

[Watch the talk on YouTube](https://youtu.be/yqHxcm0soTU).

## Watch the talk

[Distributed tracing for Node.js using OpenTelemetry](https://www.conf42.com/JavaScript_2021_Michael_Haberman_distributed_tracing_OpenTelemetry) at Conf42 JavaScript 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

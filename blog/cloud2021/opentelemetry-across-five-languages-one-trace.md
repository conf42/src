# Five languages, one trace, and the blank SSL credentials nobody mentions

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/cloud2021/opentelemetry-across-five-languages-one-trace

In short: Michael Sickles (Honeycomb.io) at Conf42 Cloud Native 2021 on porting Google's polyglot microservices demo from OpenCensus to OpenTelemetry

OpenTelemetry has a "hello world" for every language and very few examples where five languages share one trace. At Conf42 Cloud Native 2021, [Michael Sickles](https://www.conf42.com/Cloud_Native_2021_Michael_Sickles_telemetry_polyglot_environment), Solutions Architect at Honeycomb.io, took the CNCF/Google microservices demo (Go, Java, Node.js, .NET and Python on Kubernetes), ripped out its OpenCensus code and rebuilt the instrumentation in OpenTelemetry until a single checkout showed up as one trace across every service. The takeaway: auto-instrumentation gets you moving, but trace propagation breaks in small, language-specific ways, and you only find them in a real polyglot system.

## Why bother with OpenTelemetry at all?

His pitch is the lock-in argument. Vendor-specific agents mean every tool switch is a rewrite; OpenTelemetry means you instrument once and point the exporter at one vendor, or several, and compare. The demo app was a good target because it already used OpenCensus, and OpenCensus and OpenTracing merged into OpenTelemetry, so most concepts map across. In the Java service the change was close to search-and-replace: put attribute became set attribute, add annotation became add event.

He also lays out the vocabulary before the code: a span is a timed unit of work, span attributes carry context like user and session IDs, span events are point-in-time logs such as exceptions, a trace is the set of spans for one user action, OTLP is the wire format, and exporters decide where the data goes.

## How did each language behave?

He worked front end to back end, one hop at a time.

- **Go** (front end and three other services): wrap the gorilla/mux router with the OpenTelemetry middleware, add the gRPC wrapper, set up an OTLP-over-gRPC exporter with a batch span processor. Then copy and paste into the other Go services and change the service name.
- **Java** (ad service): the agent hooks into the JVM and instruments Spring, HTTP, databases and Kafka from a few environment variables. The WithSpan annotation plus Span.current let him enrich auto-created spans without starting and stopping them by hand.
- **Node.js** (payment and another service): a tracing.js loaded at startup with gRPC and HTTP plugins. The docs said the plugins would load automatically; they didn't, so he listed them explicitly. Node wasn't GA yet, and the API was already shifting from plugins to instrumentations.
- **.NET** (cart service): built on Microsoft's own diagnostics libraries, so the naming differs, but the startup wiring was straightforward.
- **Python** (email service and another): thinner documentation and a gRPC server interceptor to pick up the upstream trace ID.

## What broke?

Two things stand out. First, in Go, Node.js, .NET and Python a secure endpoint needed explicitly empty SSL credentials passed to the gRPC exporter; Java didn't, and he only found that by reading the libraries' source. Second, trace context didn't propagate until he added the automatic gRPC instrumentation in Go. "The short answer is yes. The long answer is it took me a couple of tries," Michael Sickles said at Conf42 Cloud Native 2021, on whether the grand trace finally worked.

There was also a Kubernetes casualty: with OpenTelemetry added, pods started too slowly for their readiness health checks and kept crashing, so he removed the checks for now.

## Auto-instrumentation is the floor, not the ceiling

The part worth stealing is the manual layer. On the front end he added email, zip code, state, country and session ID as span attributes, so a support ticket with a session ID turns into a query for that one user's checkout. "Auto instrumentation is good, definitely to get up and going. It's not going to be the end, be all," he said. Since then he has added baggage, so the session ID propagates to every downstream span instead of living only at the edge.

His to-do list is honest: more manual instrumentation, health checks back in, upgrades to GA versions, and injected slowness so the demo can show a tracing tool finding a bottleneck.

## Who should watch

Anyone instrumenting more than one runtime with OpenTelemetry, especially teams migrating from OpenCensus. The OpenTelemetry versions have moved on since 2021, so treat the specific API calls as history, but the propagation and TLS gotchas are the kind that still bite. His fork of the demo is linked from the talk.

## Related Conf42 talks

- Michael Haberman on [distributed tracing with OpenTelemetry](https://www.conf42.com/JavaScript_2021_Michael_Haberman_distributed_tracing_OpenTelemetry) at Conf42 JavaScript 2021.
- Dotan Horovits on [monitoring microservices](https://www.conf42.com/Cloud_Native_2021_Dotan_Horovits_monitoring_microservices) at the same event.
- Shelby Spees on [how Honeycomb moved its highest-volume service to Graviton2](https://www.conf42.com/Cloud_Native_2021_Shelby_Spees_graviton2_honeycomb_infra_spend_highestvolume_service).

[Watch the talk on YouTube](https://youtu.be/RyxqYe8TGJU).

## Watch the talk

[Using OpenTelemetry in a polyglot environment](https://www.conf42.com/Cloud_Native_2021_Michael_Sickles_telemetry_polyglot_environment) at Conf42 Cloud Native 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

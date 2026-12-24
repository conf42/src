# Start OpenTelemetry tracing with a Java agent, then add spans by hand

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/devops2023/opentelemetry-tracing-javaagent-first

In short: Nicolas Frankel (Apache APISIX) at Conf42 DevOps 2023 on OpenTelemetry tracing across APISIX, Kotlin, Python and Rust, auto then manual instrumentation

Auto-instrumentation is the free lunch of distributed tracing: one Java agent on the command line and your Spring Boot service shows up in Jaeger with spans you never wrote. Nicolas Frankel, a developer advocate with more than 20 years as a developer and architect, built a four-service demo at Conf42 DevOps 2023 to show how far that gets you with OpenTelemetry, and where you need a dependency and a couple of annotations to see what happens inside a component.

It is billed as a practical introduction and is exactly that: observability history and concepts first, then a working stack of Apache APISIX, Kotlin, Python, Rust and Jaeger under Docker Compose.

## From wall-of-screens monitoring to tracing

He starts with the old model, people watching dashboards and spotting the slight anomaly that means trouble, which stops working once a request crosses a network of components. Observability has three pillars. Metrics have moved from CPU and memory to higher-level ones like requests per second or orders. Logging raises the questions of what to log (auto-instrumented logging is easy but can leak passwords into logs), which format (write JSON directly rather than parsing human-readable lines later), where (to the console, in a container world), and how to ship, store, search and eventually delete it.

Tracing is his focus, and he offers his own definition: "tracing is a set of techniques and tools that help follow a business request across the network through multiple components."

## Traces, spans and the W3C spec

Zipkin, Jaeger and OpenTracing pioneered the field, each with its own interfaces. The W3C Trace Context specification standardised the two key concepts. A trace is the whole business transaction from entry point to the most deeply nested component and back. A span is one part of that trace inside a single component, linked to its parent span, so the parent-child chain reconstructs the flow.

OpenTelemetry implements that spec and goes beyond HTTP, for example through Kafka. It came from merging OpenTracing and OpenCensus, is a CNCF project under the Apache license, and its collector simply accepts and stores data in OpenTelemetry format. Jaeger and Zipkin both added OpenTelemetry-compatible collectors, so migrating an existing tracing setup is mostly a matter of formats and ports.

## The demo: one request, four runtimes

The request enters through Apache APISIX, which is built on Nginx with OpenResty and LuaJIT for Lua scripting, and ships an OpenTelemetry plugin. Its config names the service, points at the collector and sets sampling per route; the demo samples 100%, which he flags as not what you want in production, and adds the route ID, request method and a custom header as span attributes.

Behind it sits a catalog service in Kotlin with Spring Boot, WebFlux, coroutines and R2DBC over H2, which calls a Python pricing service (Flask) and a Rust stock service (Axum). Jaeger runs as the all-in-one image.

For the JVM, auto-instrumentation is a Java agent: a multi-stage Dockerfile builds with a JDK, runs on a JRE, downloads the agent from GitHub and starts the jar with it. Developers write nothing. The first Jaeger trace already shows APISIX, the catalog, Spring's proxied repository calls, and the calls to stock and pricing, one going straight to the service and one back through the gateway. That is a feature: "In case you misconfigure something, you can check it through the traces," Frankel said at Conf42 DevOps 2023. The trace also shows the pricing and stock calls running in parallel, a cheap check that the coroutine code does what you meant.

## Manual spans for the inside of a component

To see inside the catalog, he adds the OpenTelemetry annotations dependency and marks handler methods with @WithSpan, capturing the product ID with @SpanAttribute. One honest detail: he had to change the method signature to pass the ID explicitly just so it could be captured, since annotating the whole product object would record a memory reference. The rerun shows the extra spans and the custom header that the first run missed because of a header-name mix-up. Python got the same treatment, with the query logged manually.

His advice on order: auto-instrumentation doesn't couple your code to OpenTelemetry, so do it right away; add manual spans where you need business detail.

## Who should watch

Developers and SREs who haven't wired up tracing yet, especially on the JVM. If you already run OpenTelemetry in production, it is a refresher; the polyglot demo code is on GitHub.

## Related Conf42 talks

- Michael Haberman on [distributed tracing with OpenTelemetry](https://www.conf42.com/JavaScript_2021_Michael_Haberman_distributed_tracing_OpenTelemetry) at Conf42 JavaScript 2021.
- Dave McAllister on [OpenTelemetry for production apps](https://www.conf42.com/Site_Reliability_Engineering_2022_Dave_McAllister_opentelemetry_production_apps) at Conf42 SRE 2022.
- Nocnica Mellifera on [open-source observability with OpenTelemetry](https://www.conf42.com/DevOps_2023_Nocnica_Mellifera_open_source_observability_opentelemetry), from the same event.

[Watch Nicolas Frankel's talk](https://www.conf42.com/DevOps_2023_Nicolas_Frankel_opentelemetry_tracing)

[Watch the talk on YouTube](https://youtu.be/isRejeQY3fI).

## Watch the talk

[Practical introduction to OpenTelemetry tracing](https://www.conf42.com/DevOps_2023_Nicolas_Frankel_opentelemetry_tracing) at Conf42 DevOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

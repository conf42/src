# GoFr hands a Go service metrics, logs and traces before you write any

Conf42 Blog, 2026-12-13. https://www.conf42.com/blog/obs2024/gofr-observability-out-of-the-box

In short: Srijan Rastogi (gofr.dev) at Conf42 Observability 2024 on how the GoFr framework gives Go services metrics, logs and tracing by default

Most Go services earn their observability one library at a time: a Prometheus client here, a logger there, an OpenTelemetry setup that someone copied from the last project. At Conf42 Observability 2024, Srijan Rastogi, a Go developer on the GoFr team, shows the alternative: an opinionated open-source framework where a hello-world handler already ships with Prometheus-format metrics, structured logs, a health endpoint and distributed traces, and a two-service demo where those defaults point straight at a 4.5-second database call.

It's a framework talk by one of its developers, so the focus is what GoFr gives you, with a short refresher on observability at the start.

## The three pillars, in plain words

Srijan's refresher is brief and friendly to newcomers. Observability is understanding a system's internal state from its external output. Metrics are the gauges on your car's dashboard: speed, fuel, warning lights. Traces follow a request across services. And "think of logs as your application diary", he said at Conf42 Observability 2024: they record what happened inside the code at each point in time, the detail that metrics summarise away.

## What does a hello-world GoFr app give you?

The live build takes a couple of minutes. Create a module, `go get gofr.dev`, add a `configs/.env` file for the HTTP server, databases and a trace exporter, then in `main.go` create the app with `gofr.New()` and register a handler. GoFr handlers return an `interface{}` and an `error`, so the hello handler returns its string and nil.

Start it and the server listens on port 9000, while a separate metrics server comes up on 2121 without any extra code. That endpoint already has memory and goroutine metrics plus HTTP response metrics per route, status code and duration, all in Prometheus format. A health check answers at `/.well-known/alive`. The terminal logs are neatly formatted and can switch to structured JSON for filtering by key, with configurable log levels. Every request gets a correlation ID that doubles as its trace ID, and pasting it into GoFr's hosted tracer UI shows the span for the GET on `/hello` through the GoFr router with its timing.

On tracing, GoFr can export to Zipkin and Jaeger as well as its own tracer, and you can register custom metrics for your own use case on top of the defaults.

## Finding the slow call in two microservices

The second demo is the useful one. Two services, an order service that calls a downstream order-data service, which owns a migrations-created orders table in its database. Srijan drives traffic at both with JMeter and puts the default metrics on a Grafana dashboard (the dashboard JSON is in his repo): goroutines, memory, request counts by path, method and status code, response time heatmaps and p90, p95 and p99.9 latencies, plus database response times, query types and open connections for the data service.

A spike on the p99.9 latency in the front service leads to the data service, where POST requests are the culprit and the database took around 4.5 seconds to respond. Switching the trace exporter config to GoFr's own tracer and restarting both services gives every request a trace, which shows the path a request took across both services with method, scheme and status code. The health endpoint of the front service even reports whether its downstream service is up.

## Who should watch

Go developers starting a new microservice who'd rather not assemble an observability stack by hand, and teams evaluating GoFr. If you already run a mature OpenTelemetry setup, the conceptual part will be familiar; the demo of default metrics is the part to watch.

## Related Conf42 talks

- Aryan Mehrotra on [observable services with GoFr](https://www.conf42.com/Golang_2024_Aryan_Mehrotra_revolutionize_gofr_observable) at Conf42 Golang 2024.
- Divya Darshana on [observability for GoFr gRPC services](https://www.conf42.com/Observability_2025_Divya_Darshana_clarity_gofr_grpc) at Conf42 Observability 2025.
- Zameer Fouzan's [OpenTelemetry tracing for beginners](https://www.conf42.com/Observability_2024_Zameer_Fouzan_opentelemetry_beginners_tracing) at the same event.

[Watch Srijan Rastogi's talk](https://www.conf42.com/Observability_2024_Srijan_Rastogi_smooth_unlock_sailing)

[Watch the talk on YouTube](https://youtu.be/penoz7N1TLk).

## Watch the talk

[No More Flying Blind - Unlock Observability for Smooth Sailing with GoFr](https://www.conf42.com/Observability_2024_Srijan_Rastogi_smooth_unlock_sailing) at Conf42 Observability 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

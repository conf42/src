# GoFr, a Go framework that ships metrics and traces before your first route

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/golang2024/gofr-opinionated-go-microservice-framework

In short: Aryan Mehrotra (GoFr.dev) at Conf42 Golang 2024 on GoFr, an opinionated Go microservice framework with built-in metrics, tracing, logging and data sources

Most Go services spend their first week wiring the same things: config, logging, a database pool, Prometheus metrics, OpenTelemetry. At Conf42 Golang 2024, Aryan Mehrotra, Software Developer at GoFr.dev, demos GoFr, an opinionated open source framework that does that wiring for you, so a hello-world service already logs every request with a correlation ID, exposes metrics and can export traces.

Honest scope: Aryan works on GoFr, so this is a maintainer showing his framework. It is also a well-paced live demo that shows exactly what you get out of the box.

## What does GoFr include?

The feature list: built-in observability (traces and metrics, plus custom ones), authentication with OAuth, basic auth and API keys, fine-grained log levels that can change on the fly without a restart or redeploy, REST and gRPC APIs, configuration management, database integrations and migrations, and a circuit breaker for calls between services, so a dead dependency does not get hammered with retries. For data, it supports MySQL, Postgres and other SQL databases, Redis and MongoDB, and pub/sub over Kafka, Google Cloud Pub/Sub and MQTT.

## What does hello world look like?

Two lines are in every GoFr app: gofr.New, which initialises logging, metrics and data sources from configuration, and app.Run, which starts the HTTP server with health-check and metrics routes already registered. "By default, it starts the server on the port 8000, which we can override using the configs," Aryan Mehrotra said at Conf42 Golang 2024.

A route is a path plus a handler that takes GoFr's context and returns a value and an error. Return hello world and the response comes back as JSON wrapped in a data field, with a 200 status set by the framework according to REST conventions. That wrapper is deliberate: every service built with GoFr answers in the same shape. Every request also gets a log line with a correlation ID, the status code and how long it took.

## How much work is a database?

Config, mostly. Aryan starts MySQL in Docker, copies the connection settings from the docs into the .env file in the configs directory, and on the next start the app is connected. The handler reaches the database through the context and runs show databases. Moving to Postgres means changing the dialect in config, not the code. Turn the log level to debug and the executed queries show up in the logs, handy for tuning.

## What do you get for observability?

Metrics on a separate port, 2121 by default and configurable, with the basics already there: SQL connections in use and open, and request duration histograms by path, method and status. You can add your own counters, up-down counters, histograms and gauges from the context.

Tracing uses OpenTelemetry. Point the config at a Zipkin exporter and every request shows up as a trace from router to handler, findable by its correlation ID. With two services, one using Redis, the trace follows the call from the first service to the second and back. The demo ends on GoFr's public Grafana dashboards, imported into a local Grafana and fed by one of the repo's example servers under generated load: request counts, latencies, status codes, outbound SQL queries and Redis commands.

His closing argument is that by taking care of database connections and tracing, the framework leaves developers to focus on core functionality, which means less time to production, easier debugging and more productive developers.

## Who should watch?

Teams starting several Go microservices who want them to look and behave the same, and developers who are tired of copying observability boilerplate from the last project. If you prefer assembling your own stack from the standard library, this shows what you would be signing up for in exchange for convention.

## Related Conf42 talks

- Divya Darshana on [GoFr and gRPC observability](https://www.conf42.com/Observability_2025_Divya_Darshana_clarity_gofr_grpc) at Conf42 Observability 2025.
- Divya Darshana on [HTTP communication between APIs](https://www.conf42.com/Golang_2025_Divya_Darshana_http_communication_apis).
- Herve Ah Leung on [successful microservices architecture](https://www.conf42.com/Golang_2022_Herve_AhLeung_successful_microservices_architecture).

[Watch Aryan Mehrotra's talk](https://www.conf42.com/Golang_2024_Aryan_Mehrotra_revolutionize_gofr_observable)

[Watch the talk on YouTube](https://youtu.be/ArHN3gGBtak).

## Watch the talk

[Revolutionize Go Microservices with GoFr: Build Efficient, Scalable, and Observable Applications](https://www.conf42.com/Golang_2024_Aryan_Mehrotra_revolutionize_gofr_observable) at Conf42 Golang 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

# The OpenTelemetry Collector was the one piece that just worked

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/sre2022/opentelemetry-collector-holds-mara-together

In short: Dave McAllister (NGINX) at Conf42 Site Reliability Engineering 2022 on instrumenting NGINX MARA with OpenTelemetry - traces, metrics, logs and the gotchas

Adding observability to an existing microservices app is less about picking a tool and more about surviving the language-specific gotchas. At Conf42 Site Reliability Engineering 2022, Dave McAllister, Senior OSS Technical Evangelist at NGINX, reported how his engineering team instrumented NGINX MARA, the Modern Application Reference Architecture, with OpenTelemetry - and why the OpenTelemetry Collector ended up carrying most of the weight.

He is upfront that it is a point-in-time snapshot, from work done five or six months before the talk, in a project that was moving fast.

## What were they instrumenting?

MARA is a production-ready reference setup on Kubernetes, built around a banking app: a Python front end, a back end split between Python and Java (Spring Boot), and two PostgreSQL databases, with NGINX open source handling application networking, plus load generation and CI. Two languages and two frameworks meant any solution had to handle both and carry context across the hops.

The team started with a feature checklist across Elastic APM, Grafana, Graylog, Jaeger, OpenCensus, OpenTelemetry, StatsD, Zipkin and others, then threw it away: "this chart is very pretty and honestly kind of meaningless," McAllister said at Conf42 Site Reliability Engineering 2022, because Zipkin and Elastic APM solve different problems. The OpenCensus and OpenTracing sites both pointed to OpenTelemetry anyway.

## Logs: it works, but it eats resources

OpenTelemetry logging was in early beta, so they did not trust it for production. Logs went through Filebeat as a Kubernetes DaemonSet into Elasticsearch (deployed via the Bitnami chart with separate ingest, coordinating, master and data nodes) and Kibana. It worked, but it was resource hungry, and queries outside the preloaded indexes got awkward.

## Tracing: Python easy, Java less so

Tracing had hard requirements: it must not hurt quality of service, and it must cover both languages. The OpenTelemetry Collector worked as both agent and aggregator, feeding Jaeger. Python was straightforward: a couple of files, a requirements update, Bunyan for JSON logs, and trace IDs attached to log lines so a problem can be traced back through context.

Java was the hard part. Greenfield Java is fine; their existing Spring app was not. Spring Cloud Sleuth adds trace and span IDs, but its OpenTelemetry autoconfig was a milestone release tied to old OpenTelemetry versions, and they had to pull from Spring snapshots. Their workaround became a common telemetry module that adds standard trace names across languages, a no-op tracing implementation to measure the overhead of tracing, an error handler that writes to both logs and traces, extra attributes such as service name and instance ID, and the trace ID in a comment before every SQL statement, so you know which request produced which query. NGINX also has an OpenTelemetry module, published on the NGINX GitHub.

## Metrics: easy, with caveats

They skipped Python metrics as not meaningful for the goal. Java already used Micrometer, the default metrics API in Spring, which exports Prometheus and StatsD. Because the Collector ingests Prometheus, StatsD or OTLP, Micrometer and OpenTelemetry were never in conflict: Micrometer to a Prometheus exporter, then into the Collector, and from there to any backend.

## What would he change?

A more central store with easy correlation instead of several tools with different query languages, and a look at Loki, Graylog or the newer OpenTelemetry logging. The headline is simple: "the open telemetry collector is the thing that made this actually work," he said. The other lesson: auto-instrumentation is great when it gives you what you want, and you still need trace IDs in your logs.

## Who should watch

Teams retrofitting tracing into a polyglot Kubernetes app, especially with legacy Spring in the mix. Some version details have aged; the architecture choices have not.

## Related Conf42 talks

- Nicolas Fränkel on [OpenTelemetry tracing](https://www.conf42.com/DevOps_2023_Nicolas_Frankel_opentelemetry_tracing) at Conf42 DevOps 2023.
- Yosef Arbiv on [OpenTelemetry at Epsagon](https://www.conf42.com/Cloud_Native_2022_Yosef_Arbiv_opentelemetry_epsagon) at Conf42 Cloud Native 2022.
- Dotan Horovits on [tracing adoption in the 2022 DevOps Pulse survey](https://www.conf42.com/Site_Reliability_Engineering_2022_Dotan_Horovits_devops_observability_in_2022), also at SRE 2022.

[Watch Dave McAllister's talk](https://www.conf42.com/Site_Reliability_Engineering_2022_Dave_McAllister_opentelemetry_production_apps)

[Watch the talk on YouTube](https://youtu.be/ODQPERg82yQ).

## Watch the talk

[Adding OpenTelemetry to Production Apps: Lessons Learned](https://www.conf42.com/Site_Reliability_Engineering_2022_Dave_McAllister_opentelemetry_production_apps) at Conf42 Site Reliability Engineering 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

# Observe your APIs from the gateway, not from every service

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/obs2023/api-observability-from-the-gateway

In short: Bobur Umurzokov (Apache APISIX) at Conf42 Observability 2023 on getting logs, metrics and traces from API gateway plugins with no service code changes

Every request already passes through your API gateway, so why instrument each service separately? At Conf42 Observability 2023, Bobur Umurzokov, Developer Advocate for Apache APISIX, made that case and then demonstrated it: three APISIX plugins (HTTP Logger, Prometheus and Zipkin) give an ASP.NET Core Web API logs, metrics and traces without a line of code changing in the service.

It's an introductory talk with a project-specific demo, so expect APISIX throughout. The idea transfers to most modern gateways.

## Monitoring versus observability, for APIs

Bobur starts with why APIs deserve the attention: every service used today "either uses an API or we can assume that it's API itself," Bobur Umurzokov said at Conf42 Observability 2023, and "the success of your services depends on the integrity, availability and performance of your APIs."

Traditional API monitoring tracks what you already know to measure, like requests per second or errors per second. It tells you something is wrong, not why. Observability is the part that helps you investigate the unknown unknowns, and it isn't only for engineers: product teams want adoption and usage, sales and growth teams want to see free trials and expansion, security teams want to spot API threats.

## Why the gateway is the easy place to start

The gateway sits between every client and every upstream, so it can collect the data for all the services behind it. It also already handles the other cross-cutting concerns (authentication, authorisation, traffic control), and most observability platforms (Prometheus, SkyWalking, OpenTelemetry and others) integrate with it.

Apache APISIX itself is, in his words, one of the fastest-growing top projects of the Apache Software Foundation. Beyond the bundled plugins you can write custom ones in Java, Python, Go or JavaScript, or chain existing plugins in the dashboard's drag-and-drop plugin orchestration, for example running a second plugin only after JWT authentication succeeds.

## One plugin per pillar

- **Logs**: the logger family includes http-logger, tcp-logger, udp-logger, kafka-logger, rocketmq-logger, clickhouse-logger, google-cloud-logger, skywalking-logger and error-log-logger. The HTTP Logger plugin pushes request logs as JSON to an HTTP or HTTPS server.
- **Metrics**: the Prometheus plugin exposes the gateway's metrics for scraping, ready to graph in Grafana.
- **Traces**: the Zipkin plugin reports spans to a Zipkin collector, following the Zipkin API specification. SkyWalking and OpenTelemetry tracers are also available.

## How much setup is the demo?

Not much. Docker Compose runs a product API (one endpoint returning a product list, in-memory database), APISIX, etcd, Prometheus, Grafana and Zipkin. Through the APISIX Admin API, protected by an API key, Bobur creates an upstream pointing at the product API (round-robin by default, irrelevant with one node), then a route that references it.

Each pillar is then one curl call that adds a plugin to the route's `plugins` object. The HTTP Logger ships request logs to a mockbin.org endpoint; the Prometheus plugin exposes metrics including the per-route HTTP status counter, browsable in the Prometheus UI; the Zipkin plugin sends the trace of a call to the products endpoint to the Zipkin UI. To end, all three go onto one route in a single request. One honest moment: the Grafana dashboard shows up empty because the APISIX config still needed its Prometheus settings wired up.

The code is in his apisix-dotnet-docker repository on GitHub, on the api-observability branch.

## Who should watch

Teams running many small services behind a gateway who want baseline API telemetry before (or instead of) instrumenting each service, and anyone evaluating APISIX. The gateway sees the edge, not what happens inside a service, so this complements SDK instrumentation rather than replacing it for deep traces.

## Related Conf42 talks

- Wei Jin on [the Apache APISIX Ingress controller](https://www.conf42.com/Cloud_Native_2022_Wei_Jin_apache_apisix_ingress) at Conf42 Cloud Native 2022.
- Roman Rastiehaiev [comparing API gateways](https://www.conf42.com/Cloud_Native_2025_Roman_Rastiehaiev_api_gateways_comparison) at Conf42 Cloud Native 2025.
- Jintao Zhang on [chaos-testing the APISIX Ingress controller with Litmus](https://www.conf42.com/Chaos_Engineering_2023_Jintao_Zhang_building_robust_apache_apisix_ingress_controller_litmus_chaos) at Conf42 Chaos Engineering 2023.

[Watch Bobur Umurzokov's talk](https://www.conf42.com/Observability_2023_Bobur_Umurzokov_api_gateway_plugins)

[Watch the talk on YouTube](https://youtu.be/V8x4R6z2bAM).

## Watch the talk

[Observe your API with API Gateway Plugins](https://www.conf42.com/Observability_2023_Bobur_Umurzokov_api_gateway_plugins) at Conf42 Observability 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

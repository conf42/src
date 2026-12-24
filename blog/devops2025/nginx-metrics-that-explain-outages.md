# The NGINX metrics worth graphing, and what their spikes mean

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/devops2025/nginx-metrics-that-explain-outages

In short: Dave McAllister of NGINX at Conf42 DevOps 2025 on the core NGINX metrics, how to read spikes in connections and blocked requests, and native OpenTelemetry tracing.

A graph of active connections tells you nothing until you know what its shape means. At Conf42 DevOps 2025, Dave McAllister, senior open source technologist at NGINX (part of F5), went through the core metrics for NGINX, from connections and request rate to cache hit ratio, and then did the more useful part: reading what spikes, slow climbs and jitter in them usually mean.

It's an NGINX talk from NGINX, and Dave is upfront that NGINX Plus, the commercial product, is less his area. Most of it applies to the open source core.

## Getting the numbers out

Open source NGINX exposes its metrics through the stub status module: one line in nginx.conf gets you eight metrics plus a health check. NGINX Plus adds an API endpoint with around 130. Both can scrape logs for more. For dashboards, NGINX uses Grafana heavily internally.

Dave repeats one caveat throughout: your mileage may vary. The list is a starting point for a general-purpose NGINX deployment, not a mandate.

## The list, grouped by question

The metrics fall into a few groups:

- **Load**: active connections and request rate. Request rate is usually a daily sawtooth; a sudden spike is a marketing promotion nobody told you about, or a DDoS.
- **Latency**: request time and upstream response time together, which in a microservices setup act as endpoint measurements for both NGINX and whatever sits behind it.
- **Errors**: the status variable, mostly 4xx and 5xx. When the error rate jumps, check for an attack first, then application bugs, then misconfiguration.
- **Resources**: CPU and memory, via top, htop or vmstat for open source, or Plus endpoints.
- **TLS**: SSL handshake time. Long handshakes point at configuration, or slow hardware.
- **Throughput**: bytes sent, which is what you size for at peak. Dave borrows John Mashey here: latency lives forever, throughput costs money.
- **Security**: blocked requests.
- **Caching**: cache hit ratio, via upstream cache status, if NGINX is a reverse proxy. Higher is faster for users and lighter on the backend.

## Reading the shape

The scenarios are the best part. For active connections at a baseline of about 500, Dave walks three patterns. A spike to 1,500 is a traffic surge (or you got Slashdotted, for those who remember), a DDoS, or a load balancer funnelling traffic to one system. A gradual climb is probably growth, so capacity planning is due, unless something is saturating or your scaling isn't keeping up. Wild bouncing points to periodic jobs, a report hammering a database, or a load balancer that needs its configuration checked. In Kubernetes, he adds, a noisy neighbour on the node can make your perfectly correct app look like the culprit.

Blocked requests follow the same three shapes. Normal is a handful per minute; a sudden tenfold jump is an attack or a recent firewall or WAF change producing false positives; a slow climb means you've appeared on someone's radar; erratic bursts usually mean probing. Blocks still cost resources, so a rising block count can show up as slower responses.

## Tracing without halving throughput

Dave closes with two open source projects. The NGINX OpenTelemetry module came about because existing modules, NGINX found, cost about 50 percent of request performance; the native one costs about 10 percent. It supports W3C trace context and OTLP over gRPC, is configured inside NGINX itself, and tracing can be toggled with cookies, tokens or variables without a restart. The NGINX Prometheus exporter turns stub status or Plus API data into Prometheus metrics and also covers NGINX's Kubernetes Ingress Controller and NGINX Gateway Fabric.

His closing line borrows an old observation: careful thought plus well-placed print statements is still the best debugging tool. Today, those print statements are metrics, traces and logs.

## Who should watch

Anyone running NGINX as a web server, reverse proxy or load balancer without a clear answer to which five graphs to open first during an incident.

## Related Conf42 talks

- Prathamesh Sonpatki's [The Complete Handbook to OpenTelemetry Metrics](https://www.conf42.com/DevOps_2024_Prathamesh_Sonpatki_handbook_opentelemetry_metrics) goes deeper on the metrics model.
- Nicolas Frankel's [Practical introduction to OpenTelemetry tracing](https://www.conf42.com/DevOps_2023_Nicolas_Frankel_opentelemetry_tracing) covers the tracing side.
- Sandeep Bhat's [Developing custom Load Balancer using Envoy](https://www.conf42.com/Golang_2024_Sandeep_Bhat_custom_load_balancer_envoy) looks at the proxy layer from the Envoy side.

[Watch Dave McAllister's talk](https://www.conf42.com/DevOps_2025_Dave_McAllister_nginx_metrics_monitor)

[Watch the talk on YouTube](https://youtu.be/ZdhIWieJqzQ).

## Watch the talk

[15 NGINX Metrics to Monitor](https://www.conf42.com/DevOps_2025_Dave_McAllister_nginx_metrics_monitor) at Conf42 DevOps 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

# Three ways to get telemetry without asking developers to write any

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/platform2023/zero-code-observability-proxy-otel-ebpf

In short: Nicolas Takashi (Coralogix) at Conf42 Platform Engineering 2023 on zero-code observability from proxies, OpenTelemetry auto-instrumentation and eBPF

Ask a product team to spend a sprint adding HTTP latency metrics and watch the ticket sink to the bottom of the backlog. At Conf42 Platform Engineering 2023, Nicolas Takashi, Senior Platform Engineer at Coralogix and a contributor to Prometheus Operator and OpenTelemetry, demos three ways a platform team can hand developers request rates, latency histograms and traces without a single line of instrumentation code: the web proxy, OpenTelemetry auto-instrumentation and eBPF. His conclusion is that you rarely have to pick just one.

The talk is almost all live demo, built on open source tools (Prometheus, Jaeger, Grafana, Cilium), with a toy e-commerce checkout that calls a payment service.

## Why should the platform own the boring telemetry?

Takashi splits observability into infrastructure (pods scaling, Kafka disk throughput) and application observability, which is the hard part: p99 latency per service, messages produced to a broker, orders per minute. Frameworks often don't expose any of it, so someone has to instrument code, and that someone would rather ship features. He shows the meme of a product manager hearing "we need to instrument our code" and admits it gets low priority automatically.

His fix is to treat telemetry like CI or Kubernetes: something the platform serves. "You want to consume observability as a service," Nicolas Takashi said at Conf42 Platform Engineering 2023. Standard technical signals (HTTP, gRPC, Kafka, DB latency) come from the platform, in the same shape whatever language a service is written in, and engineers spend their instrumentation effort only on the business paths they care about.

## The proxy you already run is a telemetry source

Strategy one uses the Nginx (or HAProxy) you probably already have. The demo is a Go checkout and payment service behind an ingress proxy, plus an egress proxy acting as an ambassador container, a bit like a service mesh sidecar. An Nginx image with OpenTracing modules emits spans to Jaeger, and a Prometheus exporter turns Nginx access logs into request counts, status codes and response sizes. Load comes from Vegeta.

You get standard metrics for SLOs and a service map in Jaeger. The limit is honest: the traces only show hops between proxies, so you can't debug what happens inside a service. Two practical tips: if you start today, use the OpenTelemetry Nginx module rather than OpenTracing, and once status codes and paths live in metrics, consider dropping the 200-status access logs to save on storage and network.

## Auto-instrumentation rewrites your code at runtime

Strategy two is his favourite. A plain Flask app, with no OpenTelemetry, Prometheus or Jaeger code in it, gets the OpenTelemetry distro installed in its Docker image and is started through the `opentelemetry-instrument` wrapper. The agent patches the Python code at runtime to start trace contexts and propagate headers on HTTP calls and Kafka messages, the same trick commercial vendor agents use.

Spans go over OTLP to the OpenTelemetry Collector, which he describes as a receive, process, export pipeline. The neat bit is the spanmetrics connector, which acts as both exporter and receiver: it turns spans into call counts and duration histograms and remote-writes them to Prometheus. That powers Jaeger's Monitor tab, an APM-style view by service and operation. In the demo, p99 latency came out around 8 ms for checkout and about 1.5 ms for payment, all without touching the app. On Kubernetes, the OpenTelemetry Operator can inject the instrumentation from a pod annotation instead.

He has strong views on the standard: "And if you are using a vendor which is not supporting open telemetry format, I do recommend you move away from this vendor because it's not good for you."

## eBPF watches from the kernel

Strategy three runs on minikube with Cilium, the eBPF-based CNI, and its Hubble sub-project, which turns network flows between pods into metrics. The traffic comes from Cilium's Star Wars demo, with an X-wing and a TIE fighter sending HTTP requests to the Death Star. The Hubble UI shows who talks to whom, and the Grafana dashboards show L7 HTTP metrics by source and destination workload, with status codes and p95/p99 latency, ready for SLOs and alerts. It's application-level data, not load balancer data, and the language doesn't matter.

He's candid about the gaps. In his setup Cilium only gives metrics, not traces or logs, and the OpenTelemetry eBPF agent was still immature when he recorded the talk. He still calls eBPF a technology you must watch, profiling included.

## So which one?

His comparison table says: proxy and eBPF are technology-agnostic, auto-instrumentation depends on the language. Auto-instrumentation and eBPF give real context propagation, the proxy only between proxies. All three run on Kubernetes, VMs or bare metal, and all produce multiple telemetry types. Then he argues for combining them: proxy metrics for latency closest to the customer, auto-instrumentation for traces, eBPF for network and kernel-level data, and default dashboards and alerts on top so teams get observability on day one.

## Who should watch

Platform teams building a paved road who want a concrete starting point for default telemetry. If you already run the OpenTelemetry Operator across your fleet, the first two demos will be familiar; the comparison and the combine-them argument are still worth the time.

## Related Conf42 talks

- Shahar Azulay on [Kubernetes observability with eBPF](https://www.conf42.com/Cloud_Native_2023_Shahar_Azulay_kubernetes_observability_ebpf) at Conf42 Cloud Native 2023.
- Nicolas Fränkel on [OpenTelemetry tracing](https://www.conf42.com/DevOps_2023_Nicolas_Frankel_opentelemetry_tracing) at Conf42 DevOps 2023.
- Pranshu Srivastava on [Cilium and eBPF networking](https://www.conf42.com/Golang_2025_Pranshu_Srivastava_cilium_ebpf_networking) at Conf42 Golang 2025.

[Watch Nicolas Takashi's talk](https://www.conf42.com/Platform_Engineering_2023_Nicolas_Takashi_observability_strategies_to_not_overload_engineering_teams)

[Watch the talk on YouTube](https://youtu.be/PJDT_GzeWXg).

## Watch the talk

[Observability strategies to not overload engineering teams](https://www.conf42.com/Platform_Engineering_2023_Nicolas_Takashi_observability_strategies_to_not_overload_engineering_teams) at Conf42 Platform Engineering 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

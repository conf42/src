# The OpenTelemetry Collector config is where you swap observability tools

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/kubenative2023/opentelemetry-demo-one-collector-config

In short: Jhonnatan Gil Chaves (Globant) at Conf42 Kube Native 2023 on Kubernetes observability with OpenTelemetry, Prometheus, Jaeger and Grafana on EKS

If you want to see what a full open-source observability stack looks like on Kubernetes before you instrument a single service of your own, this is the talk. At Conf42 Kube Native 2023, Jhonnatan Gil Chaves, DevOps Engineer at Globant, builds an EKS cluster, installs the official OpenTelemetry demo with one Helm chart, and walks through metrics in Prometheus, traces in Jaeger and dashboards in Grafana. His most useful point: once the OpenTelemetry Collector sits in the middle, changing backends is a config change, not a project for every development team.

It is an introductory talk with a long demo. The first half is a Kubernetes and observability primer; the second half is where the value is.

## Why do you need eyes inside the system?

He opens with a short tour of Kubernetes architecture (control plane, etcd, kubelet, kube-proxy, pods) and then the CNCF glossary definition of observability: a system property that defines how well the system generates actionable insights from its external outputs.

His picture of the problem is a request travelling from customer to firewall, load balancer, frontend, backend, database and archive, split across microservices. Any hop can fail, and without instrumentation the engineer in the middle (his "spidey guy") has no way to tell which one. Hence the golden triangle: logs as unstructured records of events, metrics as structured quantitative measures (CPU, memory, disk), and traces as the record of how one request jumps between services. Traces are the hard one, he says, and the one that pays off most in distributed systems.

## How big is the open-source menu?

He counts the CNCF's observability and analysis category at the time: 98 monitoring tools, 21 for logging and 18 for tracing, paid and open source mixed. His picks are short: OpenTelemetry for instrumentation, filelog for logs, Jaeger for traces, Prometheus for metrics and Grafana on top. OpenTelemetry gives you auto-instrumentation (one line, or a sidecar on Kubernetes) and manual instrumentation for the parts auto can't see, depending on how mature the team is. eBPF gets a mention as the other approach, focused on efficiency, with a pointer to further reading rather than a deep comparison.

## The Collector is the seam

The architecture section is the part to rewatch. The OpenTelemetry demo ships microservices in .NET, C++, Erlang, Go, Java, JavaScript, Kotlin, PHP, Python, Ruby, Rust and TypeScript, all exporting to an OpenTelemetry Collector. The Collector config defines receivers, processors and exporters; Prometheus gets the metrics, Jaeger gets traces over gRPC, and Grafana reads both.

Don't like Jaeger? Remove it from the pipeline and add another exporter. The services don't change. As he put it, you "remove this responsibility for the development team and you add this responsibility for the it guy." That is the real argument for OpenTelemetry in a polyglot shop, and it is made with a working example rather than a slide.

## What does the demo show?

The cluster comes up with eksctl on Kubernetes 1.27, about 20 minutes of waiting compressed into a cut. Then `helm repo add` for the OpenTelemetry charts, one `helm install` of the demo, and a `kubectl port-forward` to reach the web store and Grafana. He browses the shop to generate traffic and tours the preinstalled dashboards: per-service CPU and memory recommendations, error rate and latency; the Collector's own receiver, processor and exporter stats, including accepted versus refused data; and span metrics with per-endpoint latency.

The finale is a Jaeger trace for a single request fanning out to checkout, cart, product catalog and currency services, which is the moment the golden-triangle diagram turns into something you can click. The demo code is on his GitHub (jthan24/conf42-kubenative-observability), with a sensible warning not to run it in production.

## Who should watch

Engineers starting on Kubernetes observability who want the shape of an OpenTelemetry pipeline end to end, and team leads deciding whether to standardise on the Collector. If you already run OpenTelemetry in production, skip to the demo or pick one of the deeper talks below.

## Related Conf42 talks

- Bruno Ferreira on [the OpenTelemetry Collector](https://www.conf42.com/DevOps_2024_Bruno_Ferreira_observability_opentelemetry_collector) at Conf42 DevOps 2024.
- Nicolas Frankel on [tracing with OpenTelemetry](https://www.conf42.com/DevOps_2023_Nicolas_Frankel_opentelemetry_tracing).
- Zameer Fouzan on [OpenTelemetry tracing for beginners](https://www.conf42.com/Observability_2024_Zameer_Fouzan_opentelemetry_beginners_tracing).

[Watch Jhonnatan Gil Chaves's talk](https://www.conf42.com/Kube_Native_2023_Jhonnatan_Gil_Chaves_observability_metrics_open_source_tools)

[Watch the talk on YouTube](https://youtu.be/zfDRV1yGh1M).

## Watch the talk

[Observability Ecosystem in Kubernetes: Metrics, Logs, and Traces with open source tools](https://www.conf42.com/Kube_Native_2023_Jhonnatan_Gil_Chaves_observability_metrics_open_source_tools) at Conf42 Kube Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

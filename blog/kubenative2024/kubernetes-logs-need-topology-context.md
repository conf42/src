# The Kubernetes log that errors first is rarely the one to blame

Conf42 Blog, 2026-12-11. https://www.conf42.com/blog/kubenative2024/kubernetes-logs-need-topology-context

In short: Amir Krayden (Senser) at Conf42 Kube Native 2024 on enriching Kubernetes logs with topology, metrics and deploy history to find the root cause next door.

In a distributed system, the service that throws the error is usually a victim, not the culprit. At Conf42 Kube Native 2024, Amir Krayden, Co-founder and CEO of Senser, took one real Kubernetes failure, a frontend returning server errors, and showed why logs alone send you scrubbing through the wrong node, and how topology, metrics and deployment history get you to the actual fault (a lost Redis connection one hop away) much faster.

The investigation runs in Senser's own product, so this is a vendor talk. The method, though, is tool-agnostic, and Amir says as much: the same steps work in whatever observability stack you run.

## Why aren't logs enough on their own?

The talk's thesis fits in one line: "the problem with logs is that usually they require more logs." In Kubernetes, the other logs you need sit on another node, in another pod, behind another service.

Amir gave a few reasons individual logs lack context. A human wrote them, and humans are bad at predicting the future: each log line encodes the author's past experience and assumptions about which corner cases matter. Teams review code changes carefully but rarely review what their logs will mean later. A log captures one moment of one event while other things happen in parallel. And a log knows nothing about topology: which services, nodes and infrastructure it is connected to. He listed what that costs: MTTR, total investigation time, and SRE sanity.

## What does context mean in practice?

Three things enrich a log:

- **Topology**: a live, high-level map of nodes, services and infrastructure and how they connect. Holding that in your head is hard when the system autoscales and pods are ephemeral.
- **Metrics**: CPU, memory, network latency and error rates around the moment of the log, to tell a resource problem from an application one.
- **Deployment history**: what the CI/CD pipeline shipped recently, new images or configuration changes, since a lot of errors correlate with a recent deploy.

Getting all three is hard either way. Commercial tools such as Dynatrace, Datadog and New Relic cost money for full coverage and still need dashboards built and maintained. An open source stack of OpenTelemetry, Prometheus and Grafana often means manual instrumentation, with coverage gaps, overhead and production impact. His spoiler: eBPF plus automated topology.

## How did the investigation actually go?

The log-only path is the one most of us know. The frontend log points at a gRPC connection failure to the cart service in an e-commerce app. You assume the issue is local, scrub through the logs just before and just after the event, and work up the layers from infrastructure to application, eliminating causes one by one. It works, slowly, and as Amir put it, the first thing you see "is not the source of the problem, but it's already stage two".

The enriched path starts with the map. Filtering the APIs the frontend is a client of shows the cart service, and those APIs are erroring too, which clears the frontend and moves the investigation one hop. Because the topology carries live connectivity status, the next step is visible immediately: the cart service has lost its connection to its Redis store. At that point, he said, you are about 90% of the way to the fix.

## Which pitfalls should you avoid?

- **Incomplete instrumentation.** Amir called OpenTelemetry and distributed tracing a very important part of the toolset, but most environments are partially instrumented, and the blind spots hurt. eBPF can auto-instrument without touching code.
- **Tribal knowledge.** Codify deployment history and past incidents, but leave room for situations nobody has seen.
- **Incorrect heuristics.** Without system-wide context, you fixate on the node or service where the error showed up. Assume the root cause is next door, possibly in a third-party or cloud service.

His tips: use topology, metrics and deployments together; go top-down from high-level views before drilling into logs; and consider eBPF, automated topology and AIOps for root cause analysis.

## Who should watch

On-call engineers and SREs who live in kubectl logs during incidents, and teams weighing eBPF-based observability. Expect a methodology and a product walkthrough, not a tutorial on building the map yourself.

## Related Conf42 talks

- Amir Krayden returned for [Kubernetes blind spots](https://www.conf42.com/DevOps_2025_Amir_Krayden_kubernetes_blind_spots) at Conf42 DevOps 2025.
- Shahar Azulay on [Kubernetes observability with eBPF](https://www.conf42.com/Cloud_Native_2023_Shahar_Azulay_kubernetes_observability_ebpf) at Conf42 Cloud Native 2023.
- Alok Ranjan on [unifying fragmented logs](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Alok_Ranjan_fragmented_logs_unified) at Conf42 SRE 2025.

[Watch Amir Krayden's talk](https://www.conf42.com/Kube_Native_2024_Amir_Krayden_decoding_incidents_troubleshooting)

[Watch the talk on YouTube](https://youtu.be/kVoJwOUWQuY).

## Watch the talk

[Decoding Kubernetes incidents: How to make logs work for you in real-world troubleshooting](https://www.conf42.com/Kube_Native_2024_Amir_Krayden_decoding_incidents_troubleshooting) at Conf42 Kube Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

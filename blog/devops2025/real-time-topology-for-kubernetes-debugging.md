# Real-time topology turns Kubernetes logs and metrics into a map

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/devops2025/real-time-topology-for-kubernetes-debugging

In short: Amir Krayden of Senser at Conf42 DevOps 2025 on why logs, metrics and traces miss Kubernetes failures, and how eBPF-built topology adds the missing context.

The problem with logs, Amir Krayden likes to say, is that they require more logs, and rarely in the same place. At Conf42 DevOps 2025, the co-founder and CPO of Senser argued that Kubernetes troubleshooting fails less for lack of telemetry than for lack of context, and that a continuously updated, eBPF-built topology of the cluster is the cheapest way to add it.

Senser sells in this space, but the talk is about the concept, not the product: Amir closes with tips that apply whether you use a commercial tool or open source.

## Why Kubernetes is hard to debug

Amir's list of reasons will be familiar to anyone who has held a pager for a cluster. The system is distributed, so a monolith's closed, debuggable box is gone. The line between application and infrastructure issue is blurred, because Kubernetes is itself a software layer. Pods come and go, and CI/CD pipelines keep changing config and code, so you're aiming at a moving target. Networking stacks abstraction on abstraction (DNS, proxies, CNI plugins) until sniffing packets tells you little. Noisy neighbours on a shared node make your metrics lie. Third-party containers are black boxes.

## Three pillars, built for monoliths

The classic toolkit, he argues, grew up in a world where you could see the whole application. Metrics are just numbers until something tells you whether a CPU spike is worrying or normal. Logs are fragmented, and only an engineer can tell whether a lost database connection logged in a client pod relates to an entry in the database pod. Traces show service interactions, but full instrumentation is like full code coverage: everyone wants it, and the gap between wanting and having is large, especially for legacy code.

## Topology is how engineers already think

The core idea is that troubleshooting is backtracing. An API returns an error; you check its logs and metrics, then step back to the database transaction behind it, and so on. You're walking a path on a graph whether or not you have one drawn. A static architecture diagram goes stale; a dependency map refreshed every few minutes is better; real-time topology updates continuously with new services, deployments and interactions, down to which APIs and transactions flow between elements, plus the infrastructure underneath.

Amir walks three scenarios. A pod failing readiness probes due to slow storage becomes obvious once the map shows what it depends on. Horizontal pod autoscaling under high traffic that ends in throttling becomes recognisable as an infrastructure issue when you can see the nodes and node groups behind the new pods, and knowing that, he says, is already half the solution. A misconfigured network policy shows up as a connection you expected to see but don't.

## Why eBPF is the enabler

You can derive topology from distributed traces if you're fully instrumented. The approach Amir focuses on is eBPF: small, safe programs running in the Linux kernel that hook networking, kernel calls and application calls. That gives you API-level visibility, including encrypted HTTP/2 streams, without changing application code, with low overhead if implemented well, and on every node by default because it's native to Linux.

On top of the raw data you need a data model, so the topology recognises a new pod, a node group or a database as the same kind of thing every time, without manual updates.

## The pitfalls

His warnings are useful: a map is only as good as its data, so incomplete instrumentation produces a map nobody trusts. Stale maps mean deciding today on yesterday's data. And topology is rarely a smoking gun; it points you towards the root cause rather than naming it. Start small, apply the Pareto rule, lean on Kubernetes metadata like labels, config maps and events, and grow the model as you go.

## Who should watch

SREs and platform engineers who spend incidents correlating dashboards by hand, and teams evaluating eBPF-based observability who want the reasoning before the vendor demos.

## Related Conf42 talks

- Amir Krayden's [Bridging the Gap: Real-Time Topology as the Connective Tissue Between Platform Engineering and SRE](https://www.conf42.com/Platform_Engineering_2024_Amir_Krayden_topology_engineering_sre) applies the same idea to platform teams.
- Shahar Azulay's [True Kubernetes Observability with eBPF](https://www.conf42.com/Cloud_Native_2023_Shahar_Azulay_kubernetes_observability_ebpf) covers the instrumentation layer.
- Nikolay Sivko's [Zero-instrumentation observability based on eBPF](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Nikolay_Sivko_zeroinstrumentation_observability_ebpf) shows what you get without touching code.

[Watch Amir Krayden's talk](https://www.conf42.com/DevOps_2025_Amir_Krayden_kubernetes_blind_spots)

[Watch the talk on YouTube](https://youtu.be/ibS4mKCrYCk).

## Watch the talk

[Kubernetes Minus the Blind Spots](https://www.conf42.com/DevOps_2025_Amir_Krayden_kubernetes_blind_spots) at Conf42 DevOps 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

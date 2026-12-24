# eBPF turns the Kubernetes network from blind spot to live map

Conf42 Blog, 2026-12-01. https://www.conf42.com/blog/sre2025/ebpf-lights-up-kubernetes-network-blind-spot

In short: Sai KR Pentaparthi at Conf42 SRE 2025 on eBPF network observability for Kubernetes, from dependency maps and anomaly detection to egress savings.

The service map in your wiki describes the cluster you meant to build; the kernel sees the one you actually run. At [Conf42 Site Reliability Engineering 2025](https://www.conf42.com/sre2025), Sai KR Pentaparthi showed how eBPF gives SREs that kernel-level view of Kubernetes networking: continuous, event-driven capture of service-to-service traffic, with dependency maps, anomaly detection and cost insights built on top, and without the overhead of packet capture or chatty sidecars.

It is a strategy talk with a practical adoption path at the end, pitched so that you don't need to have written a kernel module to follow it.

## Sampling loses the interesting part

Pentaparthi starts with the blind spot. With hundreds of microservices, and often a service mesh, the communication paths are dynamic and rarely match static configuration or infrastructure-as-code definitions. Traditional monitoring samples or aggregates, which is fine for trends but throws away the fine-grained sequence of events you need for transient network problems. His image for it: debugging a tangled mess of wire with the lights partially off.

eBPF flips the model. Small programs run in a sandboxed virtual machine inside the Linux kernel and fire on events such as packets being processed, system calls or kernel function entry and exit. That gives microsecond-resolution data at the source. The safety story matters for production: every program passes the kernel verifier, which checks for problems like unbounded loops and out-of-bounds memory access before it is allowed to load.

## What the kernel's view buys you

The talk contrasts eBPF with agent-based monitoring on collection model, overhead, depth, implementation and real-time analysis, then lists what teams do with the data.

Dependency discovery is the headline. Because eBPF sees all traffic, it can build a live topology of which services talk, how often and with what latency, including the undocumented and legacy relationships nobody wrote into a manifest. Watch that map over time and you see how behaviour changes under load or during deployments, and you can spot chatty services or caching opportunities.

Anomaly detection comes next: learn a baseline for latency, error rates, protocols and connection frequency per path, flag statistically significant deviations instead of maintaining brittle static thresholds, and send alerts with real context, such as which two services and which path, rather than a bare "high latency". Those detections can trigger automated responses like restarting a pod, rerouting traffic or collecting extra diagnostics.

## The case study, and the money

Pentaparthi describes a global payment processor running more than 200 interdependent microservices on Kubernetes. Per the talk, eBPF-based observability brought 70% faster troubleshooting of critical payment issues, a complete map of the service dependencies including previously unknown interactions, and automated self-healing for roughly 85% of common network issues.

The cost section is where finance starts paying attention. Precise visibility into cross-availability-zone and internet egress lets teams reroute expensive traffic, and the talk cites egress reductions of up to 43%, resource savings from trimming chatty communication, and faster scaling decisions based on observed demand rather than coarse metrics.

## Start with one cluster

The adoption advice is refreshingly modest: start small with a single cluster or even one namespace and one pain point. Pick tools from the open-source ecosystem, naming Cilium, Hubble and Pixie, or commercial platforms built on them. Check kernel support; Pentaparthi gives 4.18 or later as the general baseline, with newer kernels better for broad features. Then feed the data into what you already run, such as Grafana or Datadog for dashboards and PagerDuty or Opsgenie for alerts. His sequence is learn (ebpf.io and project docs), experiment on a kind cluster, measure against a known issue, then scale.

## Who should watch

SREs and platform engineers who own Kubernetes networking and are tired of reconstructing incidents from aggregated metrics. If you already run Cilium with Hubble in production, the first half will be familiar, but the cost and anomaly sections are a good checklist.

## Related Conf42 talks

- [Zero-instrumentation observability based on eBPF](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Nikolay_Sivko_zeroinstrumentation_observability_ebpf), Nikolay Sivko (Coroot), Conf42 SRE 2024
- [The power of Cilium for eBPF](https://www.conf42.com/Golang_2025_Pranshu_Srivastava_cilium_ebpf_networking), Pranshu Srivastava (Cloudera), Conf42 Golang 2025
- [Writing custom eBPF programs for observability](https://www.conf42.com/Observability_2025_Sooter_Saalu_writing_programs_ebpf), Sooter Saalu (Draft.dev), Conf42 Observability 2025

[Watch Sai KR Pentaparthi's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Sai_KR_Pentaparthi_xray_ebpf_o11y)

[Watch the talk on YouTube](https://youtu.be/tgOH4nK44x0).

## Watch the talk

[Network X-Ray Vision: Harnessing eBPF for Cloud-Native Observability Superpowers](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Sai_KR_Pentaparthi_xray_ebpf_o11y) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

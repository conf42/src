# Zero-Waste Cold Starts on Kubernetes: When In-Place Pod Resize Actually Pays

A talk at [Conf42 DevOps 2027](https://www.conf42.com/devops2027) by [Mohiadeen Ameerkhan](https://www.conf42.com/speaker_Mohiadeen_Ameerkhan) (Software Principal Engineer @ Dell Technologies), January 21 2027. Page: https://www.conf42.com/DevOps_2027_Mohiadeen_Ameerkhan_kubernetes_pod_resize

## Abstract

Java, .NET, and Python AI services spike to several times their steady-state CPU for the first 15–60 seconds at startup, then sit near-idle — so teams over-provision CPU and waste most of it after boot. This talk shows the fix and, more importantly, what a real benchmark revealed about it.

I benchmarked three ways to handle the spike on a real Spring Boot service and a Python spaCy AI service: peak-sized pods, a plain Burstable pod (higher limit, no webhook), and in-place pod vertical scaling — a webhook that inflates CPU at pod creation and reverts it on Ready via the pods/resize subresource, with zero restarts. The honest result: the limit gets most of the speedup (3.1×: 20.3 s vs 62.3 s), and the webhook's distinct value is the inflated request (correct scheduler/HPA/autoscaler accounting) plus CPU-bound contention — a concurrent-startup test showed it does not speed memory-bound seeding (1.04×).

You'll leave with a decision framework: when raising the limit is enough, when in-place resize pays, how the JVM -XX:ActiveProcessorCount trade-off behaves after scale-down, and how to tune HPA so a boot burst doesn't cascade.

## How to cite this talk

Mohiadeen Ameerkhan, "Zero-Waste Cold Starts on Kubernetes: When In-Place Pod Resize Actually Pays", Conf42 DevOps 2027, January 21 2027. https://www.conf42.com/DevOps_2027_Mohiadeen_Ameerkhan_kubernetes_pod_resize

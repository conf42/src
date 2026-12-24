# Observability from the kernel, and why the tool shouldn't touch your traffic

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/sre2024/observability-tools-should-only-observe

In short: Nikolay Sivko (Coroot) at Conf42 SRE 2024 on zero-instrumentation observability, mapping eBPF tracepoints to metrics, spans and profiles with no code changes

Every team that instruments by hand starts with its most critical services and, a year later, still has only those. Nikolay Sivko, Founder and CEO of Coroot, makes the case at Conf42 SRE 2024 for collecting metrics, logs, spans and CPU profiles from the kernel with eBPF instead, with no SDKs and no redeploys, and he names the exact tracepoints his open source agent hooks to do it.

It is a founder talking about his own product, Coroot, which is open source under Apache 2.0. The eBPF explanations are general enough to be useful whatever you run.

## Why not just instrument everything with OpenTelemetry?

He doesn't say don't. He says it's slow, it never reaches 100%, and it never finishes. Third-party and legacy services can't be modified. Teams instrument the critical paths first and stop there. Every new service has to remember to integrate the SDK. And with hundreds or thousands of services on dynamic Kubernetes nodes, the blind spots are exactly where the next incident hides.

Before the how, he lists the what, which is a good checklist on its own: SLIs (requests, errors, latency) per service; the same for every outbound call to services and databases; CPU, memory and disk; network latency, connectivity and packet loss; node metrics; runtime internals such as GC, thread pools, connection pools and locks; orchestrator state like unschedulable pods; logs; and profiles to explain CPU spikes.

## Which hooks does the agent use?

This is the part worth pausing the video for. He explains the three ways to attach: kprobes on any kernel function (powerful, but functions get renamed between kernel versions), tracepoints (statically defined and relatively stable, which is what Coroot prefers) and uprobes on user-space functions. Maps keep state between calls; perf maps, a ring buffer, move data to user space.

The coroot-node-agent then uses:

- `task_newtask` to see new processes by PID, with container metadata resolved from `/proc`.
- `oom/mark_victim` plus `sched_process_exit`, so a terminated process is tagged as killed by the OOM killer rather than just gone.
- `sys_enter_open` to find each container's log files and disk partitions.
- `sys_enter_connect`, `inet_sock_set_state` and `tcp_retransmit_skb` to track every TCP connection, failed handshakes and retransmissions, the latter being a decent proxy for packet loss.
- Read and write syscalls on sockets for layer 7 data, parsed in two phases: fast protocol detection in the kernel, where the verifier forbids loops and complex logic, then full parsing in user space.

For TLS, the agent reads data before encryption and after decryption: uprobes on `SSL_read` and `SSL_write` for OpenSSL users, and on Go's crypto/tls functions for Go binaries. The protocol list covers HTTP, gRPC, Postgres, MySQL, MongoDB, Redis, Memcached, Cassandra, Kafka, RabbitMQ and NATS.

## Is running code in the kernel safe for production?

Two guarantees make it reasonable. The verifier checks every program for finite complexity before it runs. And kernel-to-user communication goes through a bounded ring buffer: if the user-space side falls behind, data is overwritten, not blocked. You might lose some telemetry, but you don't slow the system. For an observability tool, he argues, that is the right trade.

## What can't eBPF tracing do?

He is upfront about it: eBPF gives you spans, not traces. OpenTelemetry SDKs generate a trace ID and propagate it; from the kernel there is no trace ID to stitch requests together. One open source tool works around this by rewriting requests to inject trace headers. He doesn't like that. Nikolay Sivko said at Conf42 SRE 2024: "I believe that observability tools should observe. They shouldn't change your data".

His answer is to support both: eBPF spans everywhere from minute one, OpenTelemetry traces where teams add the SDK. Coroot can act as an OpenTelemetry backend for logs and traces, with Prometheus for metrics and ClickHouse for logs, traces and profiles.

## What does it look like in practice?

A service map shows up a few minutes after install, with request rates, errors and latency per link. It is per instance, not per service, so you can see a Postgres primary and its two replicas and the network round-trip time between each pair. eBPF CPU profiling, at 60-second resolution by default, turns a spike on a CPU chart into a flame graph, and a comparison mode diffs it against the previous period. His example drills from a Kubernetes component's CPU chart down to the individual function calls burning it.

## Who should watch

SREs with a large estate of services they can't or won't instrument, and anyone who wants a concrete map from eBPF hooks to the signals they produce. If you already run an eBPF-based tool, the tracepoint list and the spans-versus-traces discussion are the reason to watch.

## Related Conf42 talks

- Shahar Azulay on [Kubernetes observability with eBPF](https://www.conf42.com/Cloud_Native_2023_Shahar_Azulay_kubernetes_observability_ebpf) at Conf42 Cloud Native 2023.
- Sooter Saalu on [writing your own eBPF programs](https://www.conf42.com/Observability_2025_Sooter_Saalu_writing_programs_ebpf) at Conf42 Observability 2025.
- Michele Dodic and Anastasia Archangelskaya on [AIOps with eBPF and GenAI](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Michele_Dodic_Anastasia_Archangelskaya_journey_nextgen_aio), also at Conf42 SRE 2024.

[Watch Nikolay Sivko's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Nikolay_Sivko_zeroinstrumentation_observability_ebpf)

[Watch the talk on YouTube](https://youtu.be/i_VbzftcDvk).

## Watch the talk

[Zero-instrumentation observability based on eBPF](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Nikolay_Sivko_zeroinstrumentation_observability_ebpf) at Conf42 Site Reliability Engineering (SRE) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

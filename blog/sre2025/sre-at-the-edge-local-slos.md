# SRE at the edge needs local SLOs, not a global average

Conf42 Blog, 2026-12-01. https://www.conf42.com/blog/sre2025/sre-at-the-edge-local-slos

In short: Srinivas Vallabhaneni at Conf42 SRE 2025 on adapting error budgets, CI/CD, observability and GitOps to edge devices with patchy networks.

Five nines is a cloud habit, and the edge does not care about your habits. At Conf42 Site Reliability Engineering (SRE) 2025, Srinivas Vallabhaneni, a senior software engineer, walked through what happens to SRE practice when the workload lives on a factory floor, in a vehicle or on a shipping container instead of in a region with three availability zones.

His answer is that the toolkit survives, but every tool has to be resized. Error budgets, SLOs, automation and observability all still apply. They just have to assume low power, flaky links and hardware you cannot walk up to.

## The edge is messy, so the SLO should be local

The shift he describes is simple to state. For years the default was to ship everything upstream, process it centrally and respond. That breaks down once you have millions of sensors, real-time feedback loops and limited bandwidth. So processing moves to where the data is born.

The reliability consequence is the interesting part. Vallabhaneni argues that SLOs should reflect what is realistic for each location or device type rather than one global average, and that error budgets may need to account for connectivity gaps and power limits. A device in a basement with one bar of signal is not failing its SLO; the SLO was written for the wrong device.

## Ship less, ship smarter

Most of the talk is about adapting the delivery and telemetry pipeline:

- **Containers on a diet.** Lightweight images, Alpine-based builds or distroless containers that strip out everything you don't need, to save memory and startup time on small hardware.
- **Rollouts that tolerate dropped connections.** Progressive rollouts, automated canaries, rollback mechanisms and sync pipelines that resume where they left off when the link drops.
- **Configs as versioned code.** GitOps-style workflows that sync and enforce config state across hundreds or thousands of devices.
- **Observability that summarises at the source.** Instead of forwarding every log line, detect anomalies locally and send only summarised or critical data, while keeping distributed tracing across the edge-to-cloud hop.

None of this is exotic on its own. The value is seeing it lined up as one design, where each choice assumes the network might vanish for a while.

## Policy as code is your rollback insurance

One point deserves more attention than it usually gets. On edge fleets, rollback might be slow or impossible, so Vallabhaneni puts policy as code in front of every deployment: validate against security, performance and reliability rules before anything leaves the building. Pair that with infrastructure as code and GitOps reconciliation, and drift on a device in the field gets corrected automatically. The bad config you never ship is the cheapest incident you will ever handle.

He also covers the resilience patterns you would expect, with an edge accent: circuit breaking to isolate unstable components, failover to backup nodes, smart data replication, and mesh networking so devices can route around failed links.

## Decide what runs where

The closing architecture question is the one teams actually argue about: what belongs on the device and what stays in the cloud. His split is practical. Real-time control, anomaly detection and basic analytics go local. Historical analysis and model training stay central. The winning design is a hybrid, local autonomy for fast reactions plus central coordination for learning and visibility.

The talk includes several industry examples with large percentages (defect rates, data transfer savings, latency cuts). They are presented as illustrations rather than as his own team's measurements, so treat them as motivation, not benchmarks.

## Who should watch

Platform and SRE engineers who have just been handed an IoT or industrial fleet and want a checklist of what changes. It is an overview talk with no code or tool demos. If you already run GitOps at the edge, you will mostly be nodding along; if you don't, the "what runs where" framing and per-device SLOs are worth stealing.

## Related Conf42 talks

- [Edge Intelligence Revolution: GPU-Accelerated AI at the Edge](https://www.conf42.com/Machine_Learning_2025_Sai_Prasad_Mukala_intelligence_edge_gpu) by Sai Prasad Mukala looks at the hardware side of running models on the device.
- [Rust in Edge Computing: Enhancing Performance and Security](https://www.conf42.com/Rustlang_2024_Venukumar_Chirlawar_edge_computing_security) by Venukumar Chirlawar picks a language for those tight memory budgets.
- [Self Healing Systems](https://www.conf42.com/Chaos_Engineering_2022_Nick_Hodges_self_healing_systems) by Nick Hodges goes deeper on the autonomous-recovery idea Vallabhaneni sketches.

[Watch Srinivas Vallabhaneni's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Srinivas_Vallabhaneni_edge_intelligence_optimizing)

[Watch the talk on YouTube](https://youtu.be/UPzw7_HPt2E).

## Watch the talk

[Edge Intelligence: Optimizing Distributed Systems with Real-Time Analytics at the Source](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Srinivas_Vallabhaneni_edge_intelligence_optimizing) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

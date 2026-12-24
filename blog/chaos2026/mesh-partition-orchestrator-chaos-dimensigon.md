# Who heals the healer? Chaos-testing an orchestrator mesh

Conf42 Blog, 2026-12-03. https://www.conf42.com/blog/chaos2026/mesh-partition-orchestrator-chaos-dimensigon

In short: HeliosDB's Daniel Moya at Conf42 Chaos Engineering 2026 injects delay, packet loss and a 2-vs-3 split into a five-node Dimensigon mesh, and reports what failed.

Most chaos experiments kill an application node and watch the orchestrator heal it. At [Conf42 Chaos Engineering 2026](https://www.conf42.com/chaos2026), Daniel Moya, Founder of HeliosDB, turns that around: "Who heals the healer?" He runs three experiments (link latency, packet loss and a split brain of the vault) against Dimensigon, an open source peer-to-peer mesh orchestrator, and reports the failures along with the passes.

## Know what is being claimed

The talk starts with scope. Dimensigon is a GPLv3 Python mesh with no central bastion: every node is a peer and can route. The code does TLS on the wire, optional Fernet envelopes on messages, strict-majority quorum locking, lowest-hop-cost routing and periodic health checks. Moya lists what he will not claim: Fernet encryption of vault data at rest, sub-second failover, HSMs, compliance badges. Note that this is the speaker's own project, tested on a dedicated five-node lab (version 3.0.3) with ordinary Linux tools: `tc netem` for delay and loss, nftables for the partition.

## What held

- A fresh five-node mesh was fully joined, with every node holding four of four direct cost-zero routes, 167 seconds after `compose up`, with no manual route refresh.
- A stopped node fails fast: HTTP 503 in 22 ms once no route remains. A node that is blackholed but still routed fails differently, with a 502 after the five-second proxy connect timeout (5.03 s). One is a quick answer, the other is a five-second wait, and the distinction is worth knowing before you write your alerts.
- With 200 ms (plus or minus 20) of delay on one node, forwarded pings went from 43, 118 and 46 ms to 849, 668 and 668 ms, all still HTTP 200.
- At 20% loss, eight of eight forwarded pings succeeded, the slowest at about 1.1 s.

## What did not

- **Routing is by hop cost, not latency.** The 200 ms link is still the direct cost-zero route, so traffic keeps using it.
- **High loss is still lossy.** At 80% loss, three of eight pings returned 200 (in 2.5 to 6.9 s) and five failed with 502.
- **The majority write in a 2-vs-3 partition was refused.** With master and web1 on one side and web2, db1 and monitor on the other, the majority-side vault write got HTTP 503 in 1.68 s (quorum not reached, one of five granted, three required). The minority write was refused too, after 4.80 s with two of five. Neither side committed a new key. After the heal, the pre-cut seed key reached the last node 209 seconds later, and no rejected key was left to merge.

An earlier instrumented run on the same tag had returned 204 on the majority side. He kept the take where it did not: "That is a result, not a cleanup".

## The three things to copy

Treat the orchestrator as a system under test. Give writes a majority quorum. Make timeouts explicit. And measure heal time for the data, not only for the network, "including the runs where the write does not go through." The terminal sessions are shown at a followable pace with `dshell`, Dimensigon's CLI, so you can follow the exact commands.

## Who should watch

Anyone who owns the control plane that other teams rely on for recovery: schedulers, config distribution, secret stores. If you only need chaos basics, start elsewhere; this is a measured lab walkthrough of one tool.

## Related Conf42 talks

- [Mostafa Aboelnaga's Kubernetes DNS talk](https://www.conf42.com/Chaos_Engineering_2026_Mostafa_Aboelnaga_dns_kubernetes_breaking) breaks another piece of shared infrastructure on purpose.
- [Mayank Gupta on HA databases on Kubernetes](https://www.conf42.com/Chaos_Engineering_2026_Mayank_Gupta_kubernetes_database_ha) asks who owns the failover.
- [Harini Rajendran on multi-region Kafka](https://www.conf42.com/Chaos_Engineering_2026_Harini_Rajendran_kafka_region_chaos) breaks a multi-region Kafka cluster on purpose.

[Watch Daniel Moya's talk](https://www.conf42.com/Chaos_Engineering_2026_Daniel_Moya_mesh_dimensigon_partition)

## Watch the talk

[Orchestrating Under Fire: Chaos Experiments and Mesh Partition Survival with Dimensigon](https://www.conf42.com/Chaos_Engineering_2026_Daniel_Moya_mesh_dimensigon_partition) at Conf42 Chaos Engineering 2026.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

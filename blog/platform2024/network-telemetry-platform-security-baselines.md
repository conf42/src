# Your VM flow logs are a security platform waiting to happen

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/platform2024/network-telemetry-platform-security-baselines

In short: Siri Varma Vegiraju (Microsoft) at Conf42 Platform Engineering 2024 on building a network telemetry platform that checks traffic against security baselines

Most teams collect network traffic data for one incident and then forget it exists. Siri Varma Vegiraju, Technical Leader at Microsoft, argued at Conf42 Platform Engineering 2024 that the same packets should feed a shared platform: collect every VM's ingress and egress, enrich it, store it once, and let security, compliance and capacity teams all build on top. His security example is the useful part: a traffic analyzer that checks every flow against a baseline rule and pages the security team when something talks to a database it shouldn't.

It is a compact architecture talk, about 20 minutes, with no code but a clear blueprint.

## Why build a platform instead of a tool?

He gives three reasons to want network telemetry in the first place. Zero Trust asks for network segmentation, and you can't segment a topology you can't see. Threat and anomaly detection needs the data: an unknown or malicious IP, or one identity touching a lot of resources in a short window. And compliance: if you serve government agencies or run in national security regions, network telemetry is part of your audit.

The platform framing is about not building that pipeline three times. One store, one schema, one contract, and a service team with a new scenario just comes to the platform, takes the data and runs with it.

## Collect, enrich, store, and fix the schema first

The building blocks are deliberately boring. An agent on each VM snapshots traffic every minute or two (tcpdump on Linux, WinDump on Windows) and writes it to disk; a shipping agent such as Fluentd sends it to a data sink. A streaming or batch job then enriches billions of events a day with VM metadata (name, owning account, SKU) and maps source and destination IPs to known ranges, before landing everything in the final store that consumers read.

His one warning is about the contract, not the plumbing. "it is better to think about the schema design from the beginning itself," Siri Varma Vegiraju said at Conf42 Platform Engineering 2024. Source IP, source port, destination IP, destination port, plus the VM ID you attach yourself: get that right before a dozen teams depend on it.

If you are on a public cloud, skip the agents. AWS, Azure and Oracle all offer flow logs; drop them into S3 or Azure Storage and start at the enrichment step.

## What does a security baseline look like?

Baselines are the minimum policies every team must follow, from secret scanners in the build to blocking high-risk ports like 22, where SSH brute force happens. The network version reads the telemetry store and evaluates each flow:

- A simple rule: ingress to this SQL server may only come from one known source. Anything else is non-conformant and alerts security.
- A scalable rule: tag IP ranges by role, say a range of data stores and a range of VMs, and allow ingress to the data store tag only from the VM tag.
- The strict version: if either side of a flow isn't a known service tag, mark it non-compliant.

Tags are what turn a pile of IP allowlists into rules a human can still read, which is the difference between a baseline and a spreadsheet nobody trusts.

## The same data answers other questions

Once the store exists, extensions are cheap. Security recommendations: if segmentation shows teams talking across segments, tell them how to cut that cross-traffic. Capacity: if links between VMs and a data store sit at 60 to 70 percent bandwidth, provision more before it hurts.

## Who should watch

Platform and security engineers who already have flow logs and no plan for them, and anyone designing segmentation for Zero Trust. Expect architecture diagrams and rules of thumb, not a product demo.

## Related Conf42 talks

- Atif Siddiqui on [cloud network segmentation in pursuit of Zero Trust](https://www.conf42.com/Platform_Engineering_2023_Atif_Siddiqui_cloud_network_segmentation_in_pursuit_of_zero_trust) at Conf42 Platform Engineering 2023.
- Shay Lin on [streaming aggregation of cloud-scale telemetry](https://www.conf42.com/Chaos_Engineering_2023_Shay_Lin_streaming_aggregation_cloud_scale_telemetry).
- Atif Siddiqui on [hybrid DNS with Route 53 Resolver](https://www.conf42.com/Platform_Engineering_2024_Atif_Siddiqui_hybrid_dns_route_53), including GuardDuty's DNS log analysis.

[Watch Siri Varma Vegiraju's talk](https://www.conf42.com/Platform_Engineering_2024_Siri_Varma_Vegiraju_network_telemetry_security)

[Watch the talk on YouTube](https://youtu.be/H5dYpYp6Eu0).

## Watch the talk

[Building a Network Telemetry Platform to Minimize Security Threats](https://www.conf42.com/Platform_Engineering_2024_Siri_Varma_Vegiraju_network_telemetry_security) at Conf42 Platform Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

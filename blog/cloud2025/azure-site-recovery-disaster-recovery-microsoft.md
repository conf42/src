# Azure Site Recovery, from replication to runbooks

Conf42 Blog, 2026-12-05. https://www.conf42.com/blog/cloud2025/azure-site-recovery-disaster-recovery-microsoft

In short: Somaning Turwale of Microsoft at Conf42 Cloud Native 2025 on how Azure Site Recovery replicates VMs, hits low RTO and RPO targets, and how to plan DR.

Disaster recovery used to mean backup tapes and a second data centre you hoped you would never visit. At Conf42 Cloud Native 2025, Somaning Turwale of Microsoft gave a compact tour of Azure Site Recovery (ASR): how it replicates workloads from Azure, VMware, Hyper-V and physical servers, what recovery objectives it targets, and what a sane DR plan around it looks like.

It is a short product-focused session from a Microsoft engineer about a Microsoft service, so expect the Azure view of the world. Within that scope it is well organised and quick.

## Three eras of DR in one slide

Somaning opens with history. In the early 2000s, recovery was manual (tapes, secondary data centres) and could take 24 hours or more. Virtualisation with Hyper-V and VMware cut that to hours and made testing easier. Cloud DR adds fast failover, recovery time objectives measured in minutes and orchestration, without running a second site yourself.

## How it plugs into what you run

ASR's architecture depends on the source. Azure VMs need no extra infrastructure: an agent on the VM replicates to the target region. VMware and physical servers need an on-premises appliance plus a mobility agent on each machine. Hyper-V uses the ASR provider. The point is that one service covers mixed estates.

Replication combines several techniques: real-time block replication to keep recovery point objectives near zero, compression and deduplication to cut network overhead, delta sync so only changed data moves, and VSS-integrated snapshots so applications such as SQL Server and SAP stay consistent when you fail over.

## The numbers, with the usual caveat

Somaning cites enterprise workloads achieving 15-minute RTOs and RPOs of around 30 seconds, customer deployments with a 76% reduction in downtime, DR cost reductions of 40 to 60% thanks to pay-as-you-go pricing and no secondary site, and protection scaling to 10,000 instances. These are vendor-reported figures and will depend heavily on your bandwidth, change rate and application design.

## The plan matters more than the product

The most transferable part is the planning framework, which applies to any DR tool:

- Assess workloads and decide what is truly mission-critical.
- Validate infrastructure: bandwidth, latency and initial sync.
- Test failover regularly: planned, unplanned and test failovers, so it works when it matters.
- Write recovery runbooks with step-by-step instructions for the team.
- Train people and wire alerts into monitoring (ASR integrates with Azure Monitor and Azure Automation).

A DR plan that has never been rehearsed is a theory. His recommendations amount to rehearsing it until it is boring.

He closes with where DR is heading: AI that predicts failures, post-quantum cryptography for protected data, edge-to-cloud recovery for IoT workloads, and deeper Kubernetes integration.

## Who should watch

Ops and infrastructure teams on Azure, or with VMware and Hyper-V estates considering Azure as a recovery target, who want a quick overview before reading the docs. Teams on other clouds can still take the planning checklist.

## Related Conf42 talks

- [Somaning Turwale on Azure Site Recovery](https://www.conf42.com/Chaos_Engineering_2025_Somaning_Turwale_resilience_recovery_disaster) at Conf42 Chaos Engineering 2025, a companion version of this talk.
- [Kyle Shelton (AWS) on disaster recovery preparedness using chaos engineering](https://www.conf42.com/Chaos_Engineering_2022_Kyle_Shelton_disaster_recovery_preparedness) at Conf42 Chaos Engineering 2022.
- [Srihari Pakalapati (Trader Interactive) on ransomware readiness, backup and recovery](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Srihari_Pakalapati_ransomware_readiness_backup) at Conf42 Site Reliability Engineering (SRE) 2025.

[Watch Somaning Turwale's talk](https://www.conf42.com/Cloud_Native_2025_Somaning_Turwale_resilience_disaster_mitigation), part of [Conf42 Cloud Native 2025](https://www.conf42.com/cloud2025).

[Watch the talk on YouTube](https://youtu.be/mpmdEz3Fch4).

## Watch the talk

[Enhancing Business Resilience with Azure Site Recovery: A Data-Driven Approach to Cloud-Based Disaster Recovery](https://www.conf42.com/Cloud_Native_2025_Somaning_Turwale_resilience_disaster_mitigation) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

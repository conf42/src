# How Azure Site Recovery handles failover for Azure, Hyper-V and VMware

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/chaos2025/azure-site-recovery-disaster-recovery-setup

In short: Somaning Turwale of Microsoft at Conf42 Chaos Engineering 2025 on RPO, RTO and the components Azure Site Recovery needs for each disaster recovery scenario.

A disaster recovery plan you've never failed over is a hope, not a plan. At Conf42 Chaos Engineering 2025, [Somaning Turwale](https://www.conf42.com/Chaos_Engineering_2025_Somaning_Turwale_resilience_recovery_disaster), a Senior Tech Support Engineer at Microsoft who specialises in Azure Backup and Recovery Services, walked through Azure Site Recovery (ASR): what it replicates, the components each scenario needs, and the drill schedule that keeps a recovery plan honest.

Scope check: this is a Microsoft engineer explaining a Microsoft product, and the talk is a structured tour of ASR rather than a vendor-neutral DR comparison. If you run on Azure or are considering it for DR, that's exactly what you want.

## Why a second data centre is a hard sell

Turwale starts with the traditional problem. Business continuity means surviving hardware failure, cyberattacks and natural disasters, but a secondary site costs hardware, power, cooling and staff, adds compatibility and compliance overhead, and sits idle most of the time. ASR's pitch is to replace that site with Azure: pay for what you use, and let the service automate failover and failback across on-premises and cloud workloads.

## RPO and RTO, defined plainly

He grounds the talk in the two numbers that define DR readiness. **Recovery point objective** is how much data loss is acceptable: the maximum age of the data you can restore. Lower RPO means more frequent or continuous replication. **Recovery time objective** is how fast systems must come back: the maximum downtime the business can tolerate. ASR's continuous replication and automated failover are aimed at keeping both low.

## Three scenarios, three parts lists

The core of the talk is a parts list per scenario, which is handy as a pre-flight checklist.

**Azure to Azure.** VMs replicate from a primary region to a secondary (Microsoft provides paired regions). You need a Recovery Services vault for settings and metadata, a replication policy for frequency and recovery-point retention (this is where RPO is set), a target region, a VNet and subnet that mirror the primary, public IP planning for post-failover connectivity, recovery plans that order the failover of dependent apps (database before app tier), managed disks, and optionally an Azure Automation account for runbooks during failover or failback.

**Hyper-V to Azure.** Standalone Hyper-V hosts or clusters managed by System Center Virtual Machine Manager replicate to Azure, with the same vault, replication policy and Azure target resources. Once the site is restored, you fail back to Hyper-V.

**VMware or physical to Azure.** Turwale covers only the modernised architecture, noting the classic one is on its way out. On premises you install a replication appliance on Windows Server that talks to vCenter or a standalone ESXi host, plus a mobility agent on each protected machine. One gotcha worth knowing: physical servers can't fail back to physical. You stay in Azure or fail back to VMware.

## Drills or it didn't happen

The implementation advice is where the chaos engineering audience will nod. Assess first; for VMware and Hyper-V, Microsoft's Deployment Planner can run for about a week to profile workload dependencies, network performance and RPO/RTO needs. Plan bandwidth, compliance and a rollout roadmap, and train the IT team. Then test on a schedule: he recommends regular failover drills (monthly, in one slide) plus quarterly full-scale recovery simulations, and test failovers in ASR run without touching production. Feed what the drills teach you back into the recovery plans.

## Who should watch

Infrastructure and platform engineers responsible for DR on Azure or on Hyper-V and VMware estates moving toward it, and SREs who want to know what a recovery plan in ASR actually contains. The product-level figures on cost and speed are Microsoft's framing; the component lists are the reusable part.

## Related Conf42 talks

- [Enhancing Business Resilience with Azure Site Recovery: A Data-Driven Approach to Cloud-Based Disaster Recovery](https://www.conf42.com/Cloud_Native_2025_Somaning_Turwale_resilience_disaster_mitigation) by Somaning Turwale at Conf42 Cloud Native 2025.
- [Ransomware Readiness: Backup and Recovery in the Cloud](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Srihari_Pakalapati_ransomware_readiness_backup) by Srihari Pakalapati at Conf42 SRE 2025.
- [When Clusters Collide: The Misadventures of Disaster Recovery in Kubernetes](https://www.conf42.com/Platform_Engineering_2024_Lev_Andelman_clusters_disaster_kubernetes) by Lev Andelman at Conf42 Platform Engineering 2024, for the container side of DR.

[Watch Somaning Turwale's talk](https://www.conf42.com/Chaos_Engineering_2025_Somaning_Turwale_resilience_recovery_disaster) or the [YouTube recording](https://youtu.be/-zQpPTSu6nA).

## Watch the talk

[Enhancing Resilience with Azure Site Recovery: A Modern Approach to Cloud-Based Disaster Recovery](https://www.conf42.com/Chaos_Engineering_2025_Somaning_Turwale_resilience_recovery_disaster) at Conf42 Chaos Engineering 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

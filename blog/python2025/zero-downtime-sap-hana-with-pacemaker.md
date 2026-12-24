# Zero-downtime SAP HANA starts with failover you have actually tested

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/python2025/zero-downtime-sap-hana-with-pacemaker

In short: Lurduma Reddy Thirumala Reddy of Intone Networks at Conf42 Python 2025 on SAP HANA high availability with Pacemaker and system replication.

When the database behind an SAP system goes down, the business stops with it, so a failover that has never been rehearsed is a hope, not a plan. At Conf42 Python 2025, Lurduma Reddy Thirumala Reddy, Senior SAP Consultant at Intone Networks with 17 years in SAP Basis and HANA administration, explains how to build SAP HANA environments that survive node failures using Pacemaker clusters and HANA system replication.

A scope note: the title mentions Python, but the recording is about HANA high-availability architecture and practice; scripting and automation code don't come up. If you run or plan HANA clusters, that is fine. If you came for Python, adjust expectations.

## Three pillars: fault tolerance, DR and tenants

The talk frames HANA high availability as three pillars. Fault tolerance through system replication and automatic failover. Disaster recovery across geographically separate data centres, for when a whole site is the failure. And tenant-level handling, where multiple HANA tenants get independent failover so you can recover one without disturbing the rest.

## A warm secondary, ready to take over

System replication keeps a synchronised secondary instance ready to take over when the primary fails. The goal is sub-minute failover, and the trick is preloading: a secondary that already has its data in memory doesn't need a long warm-up before it can serve. Pacemaker orchestrates the cluster and decides when the takeover happens, across both scale-up and scale-out configurations.

## Make the standby earn its keep

Standby hardware that sits idle is the classic HA budget argument. Thirumala Reddy's answer is the active/read-enabled configuration: the secondary accepts read-only queries, so reporting and other read-heavy workloads move off the primary. The abstract's pitch is doubling resource utilisation; the mechanism is spreading reads across both nodes without giving up consistency.

He also points to HANA's time travel capability for a different kind of failure: data corruption or an accidental change, where failing over would just replicate the mistake and rolling back to an earlier point in time is the real fix.

## Takeover decisions need rules, not reflexes

The section on takeover frameworks is where operations experience shows. Health assessment should combine several signals (system performance, memory, network connectivity, response times) rather than a single heartbeat, so the cluster doesn't fail over on a blip or sit still during a real outage. He points to SAP Note 2063657 as the reference for configuring failover thresholds and decision logic, and argues for adaptive strategies that put workload continuity and minimal data loss first.

## Test the failover before it tests you

The real-world stories centre on testing. A rigorous HA test programme caught a potential data-loss scenario during planned maintenance before it hit production. His test matrix covers graceful failover, primary node crashes, secondary node crashes and maintenance windows, which is a reasonable minimum for anyone whose HA design currently lives only in a diagram.

## Secure it, watch it, keep it current

The closing recommendations are the operational basics done properly: strict access control on the cluster, encryption at rest and in transit, regular security audits, Prometheus and Grafana for real-time metrics such as CPU, memory, network latency and response times, and a risk-based maintenance plan with automated patching and scheduled reviews. Design for growth with a modular architecture and automated provisioning, so adding capacity doesn't mean redesigning the cluster.

## Who should watch

SAP Basis administrators, HANA DBAs and infrastructure engineers building or auditing HANA clusters. SREs outside the SAP world will find the takeover-decision and testing advice transferable to any primary/replica database.

## Related Conf42 talks

- [Rafal Leszko's 5 Levels of High Availability, from multi-instance to hybrid cloud](https://www.conf42.com/Site_Reliability_Engineering_2021_Rafal_Leszko_high_availability_multiinstance_hybrid_cloud) (Conf42 SRE 2021)
- [Nikhil Kassetty on high availability and low latency in distributed systems with Kubernetes](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Nikhil_Kassetty_ensuring_high_availability) (Conf42 SRE 2025)
- [Sravan Kumar Nendrambaka on the next generation of SAP S/4HANA Cloud ERP with AI](https://www.conf42.com/Cloud_Native_2025_Sravan_Kumar_Nendrambaka_sap_enterprise_optimization) (Conf42 Cloud Native 2025)

[Watch Lurduma Reddy Thirumala Reddy's talk](https://www.conf42.com/Python_2025_Lurduma_Reddy_Thirumala_Reddy_hana_availability_pacemaker)

[Watch the talk on YouTube](https://youtu.be/HF1vhSnmJV8).

## Watch the talk

[Achieving Zero-Downtime SAP HANA: High Availability with Python and Pacemaker Clusters](https://www.conf42.com/Python_2025_Lurduma_Reddy_Thirumala_Reddy_hana_availability_pacemaker) at Conf42 Python 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

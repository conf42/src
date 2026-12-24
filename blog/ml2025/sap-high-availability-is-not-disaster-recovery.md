# High availability is not disaster recovery for cloud SAP systems

Conf42 Blog, 2026-11-29. https://www.conf42.com/blog/ml2025/sap-high-availability-is-not-disaster-recovery

In short: Naveen Karuturi of Pacific Gas and Electric explains at Conf42 Machine Learning 2025 how to layer HA and DR for cloud SAP, with HANA, Oracle and SQL Server options.

Many SAP teams have high availability and assume they are covered; Naveen Karuturi's point is that a regional outage does not care. At Conf42 Machine Learning 2025, Karuturi, Senior SAP Basis Administrator at Pacific Gas and Electric Company, explained why high availability (HA) and disaster recovery (DR) solve different problems, and walked layer by layer through building both for SAP in the cloud.

## Downtime is a supply chain problem within hours

Karuturi sets the stakes with cited figures. SAP underpins ERP at about 84% of Fortune 500 companies. A minute of core SAP downtime costs an average of $8,750, and incidents without proper HA can stretch past four hours and $2.2 million. The operational impact arrives fast: 87% of organisations see significant supply chain disruption within eight hours of SAP downtime, and 64% see customer-facing impact within the first two.

## Same region versus another region

The distinction is the core of the talk:

- **High availability** keeps the system running through component failures inside the primary environment, using redundancy and automated failover across availability zones in one region. He puts it at 15 to 22% on top of base infrastructure cost. A failed server or storage device should go unnoticed by users.
- **Disaster recovery** covers events that take out a whole environment, like a data-centre outage or a hurricane, by recovering in a geographically separate region. Depending on recovery objectives, it adds 28 to 47% to total cost.

Then the uncomfortable statistic: 87% of production SAP environments have some basic HA, but only 53% have fully documented and tested DR plans, even though 76% call SAP business critical. Organisations running both report 35% fewer operational disruptions than those with partial setups.

## HA is built in three layers

**Infrastructure**: compute spread across availability zones, redundant network paths and load balancers, and replicated cloud storage.

**Database**: the replication option depends on your platform. SAP HANA System Replication keeps a real-time standby and recovers in two to five minutes; Karuturi says about 84% of HANA deployments use it. Oracle Data Guard gives synchronous or near-synchronous replication with three-to-seven-minute recovery. SQL Server Always On availability groups average around four minutes.

**Application**: load-balanced SAP application servers that keep about 95% of normal throughput when one fails, clustering for the ABAP and Java central services (ASCS and SCS) with recovery around 2.5 minutes, enqueue replication so in-flight locks survive an enqueue server failure, and automated failure detection that starts recovery within 12 to 30 seconds.

## DR is backups, replication and orchestration

DR stacks three more pieces: regular backups, cross-region replication and automated recovery orchestration that removes manual steps under pressure. Done properly, he says mature DR cuts recovery time by 72%, from an average of 18.7 hours to 5.2.

On providers, he compares AWS (multi-AZ deployments, EBS snapshots and Elastic Disaster Recovery, with RPOs of one to five minutes), Azure (availability zones, Site Recovery and Azure Backup, with RPOs of five to fifteen minutes) and GCP (regional persistent disks and cross-region backup copies). Every cloud has the building blocks; the job is picking the right ones for your SAP estate.

## Practise until it is boring

His implementation advice: start from a business impact analysis (organisations typically spend 8 to 15% of SAP infrastructure budget on resilience), protect every layer, automate wherever possible, and test regularly. Organisations running quarterly recovery drills nearly double their success rate in real events compared with annual testers. Define RTO and RPO explicitly; he cites teams that do recovering 2.6 times faster, from 12.3 hours to 4.7.

The best line is about muscle memory: when a real crisis hits, practice is what makes the system resilient.

## Who should watch

SAP Basis administrators, infrastructure architects moving SAP to the cloud, and anyone whose DR plan has not been tested since it was written. It is a structured overview rather than a hands-on runbook.

## Related Conf42 talks

- Kyle Shelton on [disaster recovery preparedness using chaos engineering](https://www.conf42.com/Chaos_Engineering_2022_Kyle_Shelton_disaster_recovery_preparedness), a way to run those drills.
- Somaning Turwale on [cloud-based disaster recovery with Azure Site Recovery](https://www.conf42.com/Chaos_Engineering_2025_Somaning_Turwale_resilience_recovery_disaster).
- Sravan Kumar Nendrambaka on [AI in the next generation of SAP S/4HANA Cloud](https://www.conf42.com/Cloud_Native_2025_Sravan_Kumar_Nendrambaka_sap_enterprise_optimization).

[Watch Naveen Karuturi's talk](https://www.conf42.com/Machine_Learning_2025_Naveen_Karuturi_recovery_strategies_availability)

[Watch the talk on YouTube](https://youtu.be/ZxD8gPvOiP8).

## Watch the talk

[Optimizing High Availability & Disaster Recovery for Cloud SAP Systems: Strategies for Continuity](https://www.conf42.com/Machine_Learning_2025_Naveen_Karuturi_recovery_strategies_availability) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

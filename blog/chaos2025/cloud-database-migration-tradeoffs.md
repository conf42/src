# Moving databases to the cloud, and the trade-offs that come with it

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/chaos2025/cloud-database-migration-tradeoffs

In short: Prashanth Reddy Kora of Centene Corporation at Conf42 Chaos Engineering 2025 on cloud DBMS elasticity, migration risk, vendor lock-in and a pilot-first plan.

Moving a database to the cloud trades hardware problems for planning problems. At Conf42 Chaos Engineering 2025, [Prashanth Reddy Kora](https://www.conf42.com/Chaos_Engineering_2025_Prashanth_Reddy_Kora_chaos_cloud_systems), Cloud Database Engineer at Centene Corporation, gave a short tour of cloud database management systems: why organisations move, what breaks during the move, and a pilot-first plan for doing it without drama.

A note on scope before you press play. The title and abstract promise chaos engineering for cloud databases, with simulated failures and stress tests. The recording is a broader overview of cloud DBMS adoption, and failure injection doesn't come up. Judge it as an executive-level briefing on cloud databases, and it does that job briskly.

## Why teams move

Kora's case for the cloud rests on three properties. Elasticity: a cloud DBMS can scale from gigabytes to petabytes without downtime, so you stop provisioning for a peak you hit twice a year. Multi-tenancy and pay-per-use: you share infrastructure and pay for what you consume, with security patches and updates handled by the provider. Serverless options: backups, scaling and maintenance move to the platform, which shrinks the operational work your team carries.

He backs this with a series of industry figures on market growth, cost reduction and performance. Treat those as the motivation slide they are; your own bill and benchmarks are the numbers that matter.

## What goes wrong on the way

The more useful slide is the one on problems, because these are what usually derail a migration:

- **Migration complexity.** Data integrity issues, downtime risk and schema compatibility problems are the usual suspects. His answer is careful planning, robust testing and a staged execution strategy.
- **Vendor lock-in.** Once your data and your queries depend on one provider's features, leaving gets expensive. Kora recommends portable architectures and a written exit strategy from day one. Nobody plans the breakup at the wedding, but databases make it worth doing.

Security and availability round out the picture: providers invest in encryption, threat detection and compliance tooling, and managed offerings come with uptime commitments, but it is still your job to pick a configuration that meets your continuity needs.

## Where cloud databases are heading

Three trends get a mention: NoSQL databases for unstructured, high-volume workloads; hybrid approaches that mix relational and NoSQL stores for different jobs; and cloud native applications built on serverless and microservices from the start. He also notes the career angle: cloud database skills are in demand, so learning them is a sound bet for DBAs.

## A three-step migration plan

The closing advice is the bit to keep:

1. **Assess.** Analyse database workloads, compliance requirements and peak usage patterns before you talk to any vendor.
2. **Explore options.** Compare AWS, Azure and Google Cloud on cost, scalability and security features for *your* workload.
3. **Pilot, then migrate.** Start with a small slice of the data (he suggests 10 to 15 percent), and run old and new in parallel to keep downtime down.

That pilot is also where the chaos engineering promise in the title would naturally fit: fail over the replica, kill a connection pool, and see whether the new setup behaves before the full cutover.

## Who should watch

Managers and architects who need a quick briefing on cloud DBMS before a migration discussion, and DBAs planning their first move off premises. If you want failure injection against a live database, pair it with one of the talks below.

## Related Conf42 talks

- [Optimizing IoT Data Management: Harnessing Cloud Database Systems for Scalability, Cost-Efficiency, and Security](https://www.conf42.com/Internet_of_Things_IoT_2024_Prashanth_Reddy_Kora_cloud_database) by Prashanth Reddy Kora at Conf42 Internet of Things 2024, the same speaker on an IoT angle.
- [Mastering Multi-Cloud Database Resilience: Oracle & SQL Server in a Cloud-Native World](https://www.conf42.com/Incident_Management_2025_Adithya_Sirimalla_multicloud_databases_resilience) by Adithya Sirimalla at Conf42 Incident Management 2025.
- [Strategies for Reliable Database Schema Migrations](https://www.conf42.com/Kube_Native_2024_Rotem_Tamir_database_schema_reliable_migrations) by Rotem Tamir at Conf42 Kube Native 2024, for the schema-compatibility problem.

[Watch Prashanth Reddy Kora's talk](https://www.conf42.com/Chaos_Engineering_2025_Prashanth_Reddy_Kora_chaos_cloud_systems) or the [YouTube recording](https://youtu.be/l_GiRFT_aD0).

## Watch the talk

[Harnessing Chaos Engineering for Scalable, Cost-Efficient, and Secure Cloud Database Systems](https://www.conf42.com/Chaos_Engineering_2025_Prashanth_Reddy_Kora_chaos_cloud_systems) at Conf42 Chaos Engineering 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

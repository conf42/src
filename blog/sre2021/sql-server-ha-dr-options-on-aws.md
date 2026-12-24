# SQL Server HA/DR on AWS, from VSS snapshots to distributed AGs

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/sre2021/sql-server-ha-dr-options-on-aws

In short: Asif Mujawar (AWS) at Conf42 Site Reliability Engineering 2021 on SQL Server HA/DR on AWS, tier by tier, and how a passive secondary halves the licence

Microsoft SQL Server has more high availability options than most teams have runbooks for, and almost all of them were designed for a single data centre with a SAN. At Conf42 Site Reliability Engineering 2021, Asif Mujawar, Senior Specialist Solutions Architect for databases at AWS, maps each one onto AWS, from backups and snapshots to failover cluster instances and distributed availability groups, and ends with a licensing trick: a truly passive secondary can halve the cores you pay for.

It is an AWS talk by an AWS architect, so the services are AWS's, but the decision tree (what fails, what protects you from it, at what RTO) carries over to any platform.

## RDS or EC2?

The first fork is who does the undifferentiated heavy lifting. Amazon RDS for SQL Server is managed and licence-included: backups, patching and Multi-AZ come with a checkbox. SQL Server on EC2 is a VM you run yourself, with bring-your-own-licence as an option. You pick EC2 when you need what RDS does not offer, such as Always On setups you design yourself, log shipping, or third-party maintenance scripts like Ola Hallengren's.

## Which HA/DR tier do you need?

Asif sorts the options into three tiers by what they protect:

- **Simple**: VM and guest-level failures. On AWS, EC2 auto recovery moves an instance to a healthy host, the cloud's answer to vMotion, plus backup and restore.
- **Standard**: adds SQL Server instance failures, via failover cluster instances (FCI) or basic availability groups.
- **Mission critical**: adds database-level protection with availability groups, aiming for seconds of RTO, zero data loss, minimal downtime for planned maintenance and readable replicas for read scaling.

## Backups are half the story

On RDS, automated daily snapshots are kept for seven days by default and up to 35. Need ten years for compliance? User-initiated snapshots survive even deleting the instance, so a scheduled job can take them and expire them. Transaction log backups every few minutes give point-in-time restore into a new instance.

On EC2, the server-level backup is an EBS snapshot: incremental, point-in-time, and with fast snapshot restore to skip the lazy-loading performance lag. For consistency, use VSS-enabled snapshots; AWS Systems Manager can install the agent, flush buffers, pause I/O, snapshot and resume in under 10 seconds with one API call. With hundreds of instances, State Manager targets them by tag, maintenance windows keep backups out of business hours, and rate controls stop every instance backing up at once. Native backups go to S3 and age down through Infrequent Access and Glacier so ten-year retention does not cost premium storage prices.

Restore is the other half: he argues for automating it with Systems Manager Automation documents, because a tested workflow removes human error in the middle of a disaster.

## FCIs, and when a stretch cluster stops being a bad idea

Failover cluster instances (since SQL Server 2008) share storage between nodes. On AWS that can be multi-attach EBS, Storage Spaces Direct, or Amazon FSx for Windows File Server as an SMB share, which also lets you provision throughput for the whole file system rather than per volume. Put the file share witness in a third AZ to keep quorum safe from split brain.

On premises, stretch clusters are usually a no. He speaks from experience:

> "I've been bitten myself in the past when I did decide to do these stretch cluster"

Asif Mujawar said that at Conf42 Site Reliability Engineering 2021, explaining that network blips cause false failovers. AWS's low-latency links between AZs, he argues, make a multi-AZ FCI stretch cluster practical.

## DR and availability groups

For region-level disasters: log shipping (around since SQL Server 2000, four steps, schedules as short as five minutes, and a pause button when you spot corruption), and CloudEndure Disaster Recovery for block-level replication, which is a paid service for DR but free for migration.

Availability groups replaced database mirroring. Basic AGs in Standard edition allow two replicas and one database, with no readable secondary. Full AGs replicate synchronously across AZs behind a listener, so the application never notices a failover. Across regions, either stretch one cluster with an asynchronous, manually failed-over replica, or use a distributed AG: two independent clusters, with a forwarder replica in region B feeding its local secondary, so a region swap keeps the same protection. On RDS Multi-AZ, a mirroring failover takes one to two minutes because of DNS propagation; with Always On, it is under 10 seconds.

## The licence maths

Two Enterprise nodes, both used (OLTP on one, reporting on the other), means licensing 12 cores. Keep the secondary passive and license only 6, then spin up a licence-included reporting instance from a VSS snapshot when needed, possibly downgrading to Standard edition.

## Who should watch

DBAs and SREs moving SQL Server estates to AWS, or inheriting one there. It is a long, option-by-option tour, so keep a notepad handy for your RTO and RPO targets.

Related Conf42 talks: [Andrew Pruski on chaos engineering for SQL Server](https://www.conf42.com/Chaos_Engineering_2020_Andrew_Pruski_sql_server), [Kyle Shelton on disaster recovery preparedness](https://www.conf42.com/Chaos_Engineering_2022_Kyle_Shelton_disaster_recovery_preparedness), and from the same event [Rafal Leszko on high availability in multi-instance hybrid cloud setups](https://www.conf42.com/Site_Reliability_Engineering_2021_Rafal_Leszko_high_availability_multiinstance_hybrid_cloud).

[Watch Asif Mujawar's talk](https://www.conf42.com/Site_Reliability_Engineering_2021_Asif_Mujawar_Microsoft_SQL_server_HADR)

[Watch the talk on YouTube](https://youtu.be/mDf0Zf2iBJY).

## Watch the talk

[Microsoft SQL Server HA/DR on AWS](https://www.conf42.com/Site_Reliability_Engineering_2021_Asif_Mujawar_Microsoft_SQL_server_HADR) at Conf42 Site Reliability Engineering 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

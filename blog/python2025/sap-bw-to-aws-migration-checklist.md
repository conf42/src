# Moving SAP BW to AWS starts with an honest inventory

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/python2025/sap-bw-to-aws-migration-checklist

In short: Gopikrishna Yeturi of LTIMindtree at Conf42 Python 2025 on migrating SAP BW to AWS, from assessment and migration services to post-move testing.

An SAP BW system is rarely just a data warehouse; it is a web of extractors, ERP connections and reports that finance relies on at month end. At Conf42 Python 2025, [Gopikrishna Yeturi](https://www.conf42.com/Python_2025_Gopikrishna_Yeturi_sap_migration_performance), Senior Specialist in package implementation at LTIMindtree, outlined a strategy for moving SAP BW from on-premises to AWS, built around a thorough assessment up front and three rounds of testing at the end.

Scope check: this is a short consultant-style overview of the migration plan. There is no Python and no code in it, despite the event; it is useful as a checklist for SAP and cloud teams, less so as an engineering deep cut.

## Measure the estate before you move it

Yeturi's first step is assessment. BW landscapes routinely hold terabytes and sometimes reach petabytes, and that volume drives the infrastructure you will need. Just as important is the dependency map: connections to ERP platforms, the various data sources feeding BW and the enterprise reporting tools reading from it. Document all of it before planning the cut-over, he argues, or the integration surprises arrive after go-live.

## The AWS toolbox for the move

He names three AWS services for the migration itself:

- **AWS Migration Hub** to track the whole programme in one place and give every team the same view of progress.
- **AWS Server Migration Service** to automate server moves and reduce manual steps and downtime.
- **AWS Database Migration Service** for the database, with ongoing replication to keep downtime low and data intact.

For getting large data sets across, he pairs Amazon S3 as durable object storage for BW data with AWS Direct Connect, a private dedicated link that avoids pushing a petabyte through the public internet. Anyone who has watched a multi-terabyte transfer crawl over a VPN will appreciate that line item.

## Tune for the cloud, not the old data centre

Once on AWS, performance comes from matching resources to BW's workload: provisioned-IOPS EBS volumes for consistent I/O, memory-optimised or compute-optimised EC2 instances chosen for the query profile, and Auto Scaling to follow demand rather than sizing for the peak all year. He also calls for BW parameters tuned for cloud-specific configuration and queries optimised to cut processing time, with cost reviewed alongside performance.

The abstract promises 40 percent shorter timelines and 30 percent better query performance. In the recording these are not tied to a specific named migration, so read them as the outcome the approach aims for.

## Three kinds of testing after cut-over

The section most teams underinvest in is post-migration testing, and Yeturi gives it three passes. Functional testing, run by the functional team, confirms data loads, reports and analysis behave as before. Performance testing puts the new system under realistic load scenarios, because BW is a high-volume, resource-hungry system and the first month-end close is a bad time to discover a bottleneck. Security testing matters because BW and ERP systems are audited; data integrity and confidentiality have to be demonstrable, not assumed.

## Who should watch

SAP basis and BW teams, and cloud architects asked to plan their company's first SAP move to AWS, will get a tidy sequence to adapt. Engineers looking for Python content or migration war stories should pick another session.

## Related Conf42 talks

- [A Chaos-Resilient Migration Framework for SAP SRM Performance](https://www.conf42.com/Chaos_Engineering_2025_Gopikrishna_Yeturi_performance_migration_framework), Yeturi's own talk at Conf42 Chaos Engineering 2025.
- [The Next Generation of SAP Cloud ERP with AI](https://www.conf42.com/Cloud_Native_2025_Sravan_Kumar_Nendrambaka_sap_enterprise_optimization) by Sravan Kumar Nendrambaka at Conf42 Cloud Native 2025.
- [AI-Driven Master Data Governance for Agile Incident Management in SAP](https://www.conf42.com/Incident_Management_2025_Gobinath_Kasimayan_sap_governance_agility) by Gobinath Kasimayan at Conf42 Incident Management 2025.

[Watch Gopikrishna Yeturi's talk](https://www.conf42.com/Python_2025_Gopikrishna_Yeturi_sap_migration_performance) or the [YouTube recording](https://youtu.be/qgljhGMOOYE).

## Watch the talk

[Next-Gen SAP BW Migration: Seamless AWS Cloud Transformation with Enhanced Performance and Scalability](https://www.conf42.com/Python_2025_Gopikrishna_Yeturi_sap_migration_performance) at Conf42 Python 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

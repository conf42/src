# Oracle-to-AWS migrations fail on dependencies you didn't map

Conf42 Blog, 2026-11-29. https://www.conf42.com/blog/ml2025/oracle-to-aws-migration-starts-with-dependencies

In short: LTIMindtree's Krishna Anumula at Conf42 Machine Learning 2025 on a phased framework for migrating Oracle databases to AWS, from assessment to cost tuning.

Most database migrations don't fail on the copy; they fail on the system nobody knew was reading that table. At Conf42 Machine Learning 2025, Krishna Anumula, Specialist in System Management at LTIMindtree, walked through the framework behind an Oracle-to-AWS migration he recently delivered, and the stage he spends the most time on is the one before any data moves.

His framing is that a migration is a business change as much as a technical one: you're trading capital-heavy hardware cycles for consumption-based pricing, and that only pays off if the move is planned around how the business works.

## Assess first, and more than once

The pre-migration assessment has three parts. Workload performance analysis looks at compute requirements, data integration and system capabilities; his abstract cites that 62% of enterprises struggle with data complexity during migration. Dependency mapping is the big one: he puts 47% of migration failures down to gaps in understanding how systems interact. Readiness evaluation closes it out, and his practical advice is to plan on three to five assessment iterations before the real cutover. The more thorough the preparation, the quieter the weekend.

## RDS or EC2 is a licensing question as much as a technical one

AWS gives Oracle shops two main paths. Amazon RDS is the managed option: backups, patching and scaling are automated, and Anumula cites up to 45% less database management overhead. Self-managed Oracle on EC2 suits complex requirements that need fine-grained configuration, and it supports Bring Your Own License, which matters if you already own Oracle licences.

## Pick the migration type deliberately

He distinguishes three techniques:

- **Homogeneous** (Oracle to Oracle): the least complex, with minimal compatibility risk.
- **Heterogeneous** (Oracle to MySQL, or even MongoDB): needs schema conversion and data transformation up front, but is also a chance to modernise.
- **Hybrid**: a phased mix of the two, migrated incrementally to reduce risk. This is the one his team defaults to.

The overall flow is assessment, preparation (aligning the plan with business objectives), migration with AWS Database Migration Service to keep downtime minimal, and validation of data integrity, performance and functionality afterwards. He's emphatic about testing through every environment (dev, UAT, pre-prod) before production.

## Network and security come before the first byte

The security model is layered: encryption at rest and in transit, access policies and continuous monitoring; AWS Direct Connect for dedicated private links, with VPN tunnels on top; and VPCs with subnets and security groups to control which resources can reach the database. AWS's native controls cover Oracle-specific needs such as database-level encryption and access control.

## Cost tuning never ends

Post-migration, the work turns into a loop: analyse resources for under-use, scale dynamically with real demand, monitor with Amazon CloudWatch to catch bottlenecks early, and keep refining because the cloud bill moves with the workload. He closes on organisational readiness (training teams on AWS, change management) and treating the migration as an ongoing programme rather than a one-off project.

## Who should watch

DBAs and infrastructure leads planning an Oracle exit or a lift to RDS, and project managers who need a phase plan to put in front of stakeholders. It's a methodology talk; there's no DMS configuration walkthrough, so bring your own runbook.

## Related Conf42 talks

- Sunil Yadav on [engineering high availability for Oracle databases in the cloud](https://www.conf42.com/Platform_Engineering_2025_Sunil_Yadav_availability_oracle_database).
- Adithya Sirimalla on [multi-cloud database resilience for Oracle and SQL Server](https://www.conf42.com/Incident_Management_2025_Adithya_Sirimalla_multicloud_databases_resilience).
- Gopikrishna Yeturi on [a chaos-resilient migration framework for SAP SRM](https://www.conf42.com/Chaos_Engineering_2025_Gopikrishna_Yeturi_performance_migration_framework).

[Watch Krishna Anumula's talk](https://www.conf42.com/Machine_Learning_2025_Krishna_Anumula_oracle_migrations_aws)

[Watch the talk on YouTube](https://youtu.be/QZGuGcnRJUA).

## Watch the talk

[Strategic Framework for Successful Oracle Migrations to AWS: Navigating the Future](https://www.conf42.com/Machine_Learning_2025_Krishna_Anumula_oracle_migrations_aws) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

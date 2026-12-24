# Stop patching your database and pick the one built for the job

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/cloud2021/aws-purpose-built-databases-managed

In short: Akanksha Sheoran (AWS) at Conf42 Cloud Native 2021 on moving off self-managed databases to managed, purpose-built AWS engines like Aurora and DynamoDB

One relational database doing every job for every service is the last monolith in a lot of microservice architectures. At Conf42 Cloud Native 2021, [Akanksha Sheoran](https://www.conf42.com/Cloud_Native_2021_Akanksha_Sheoran_save_grow_innovate_databases), EMEA Business Development Manager at AWS, made the case for two moves: hand the undifferentiated database work to a managed service, and replace the one-size-fits-all database with engines picked per access pattern.

To be clear about scope: this is an AWS portfolio talk from AWS, a tour of the managed database line-up and the migration tooling around it, with no demo. If you want a map of which AWS database fits which workload, it delivers that in about 25 minutes.

## What's driving the change?

She names three trends. Data from phones, watches and IoT devices, which by AWS's own estimate grows 10x every five years. Microservices, because applications now need to reach millions of users globally with millisecond responses, and small teams want to ship without taking the whole site down. And DevOps, which pushes code to production faster through CI/CD. Together, she argues, they create demand for purpose-built databases rather than a single shared engine.

## Why stop running your own?

The self-managed list will be familiar to anyone who has carried a database pager: installing hardware and software, patching, making sure backups exist and actually restore, and capacity planning months ahead, where you overbuy to be safe or underbuy and eat downtime. "Many dbas don't even know how the databases will handle an instance failure until it actually happens," Akanksha Sheoran said at Conf42 Cloud Native 2021.

Her pitch for the managed model is that AWS takes patching, minor upgrades, backups, failover and storage scaling, and the DBA's time goes to schema design, query optimisation and access control instead.

## Which engine for which job?

AWS counted 15 purpose-built database engines at the time. She walks through the families:

- **Relational**: Amazon RDS with seven engines (MySQL, PostgreSQL, MariaDB, SQL Server, Oracle and others), and Aurora.
- **Key-value**: DynamoDB, for shopping carts and product catalogues.
- **Document**: DocumentDB, MongoDB-compatible, for catalogues and mobile apps.
- **In-memory**: ElastiCache for Redis and Memcached, for caching and gaming.
- **Wide-column**: Keyspaces, Cassandra-compatible.
- **Graph**, for social networks and fraud detection; **time series**, for monitoring; and **ledger**, an immutable cryptographic log for finance, HR and invoicing.

## What do Aurora and DynamoDB actually promise?

The numbers she gives for Aurora: MySQL- and PostgreSQL-compatible, three to five times the throughput when you lift and shift MySQL or PostgreSQL onto it, storage in 10 GB segments each replicated six ways across availability zones, writes surviving the loss of two of six copies and reads surviving three. She also positions it as the licence-free exit from commercial databases and their audits.

For DynamoDB: more than 10 trillion requests per day across the service, peaks above 20 million requests per second, encryption at rest by default, point-in-time recovery, and Lambda triggers on item-level changes. DocumentDB gets MongoDB compatibility, CloudWatch metrics and up to 15 read replicas.

## How do you get there?

The migration section is the most practical part. The Database Freedom programme offers advice, workshops and partners for leaving Oracle, SQL Server, Netezza, Teradata, Cassandra or MongoDB. Free migration playbooks walk through common hurdles. The Database Migration Service (DMS) handles both homogeneous moves (MySQL to MySQL) and heterogeneous ones (a commercial engine to Aurora), and the Schema Conversion Tool translates schemas, stored procedures and embedded SQL in application code.

## Who should watch

Teams weighing a move from self-managed or commercial databases onto AWS, and architects splitting a shared database along service lines. If you already run Aurora and DynamoDB in production, you'll know most of this; the purpose-built framing is still a useful checklist to hold your current schema up against.

## Related Conf42 talks

- Erez Berkner on [what happens when DynamoDB explodes](https://www.conf42.com/Cloud_Native_2022_Erez_Berkner_dynamodb_explodes_guide) at Conf42 Cloud Native 2022.
- Samuel Baruffi on [Amazon Aurora DSQL](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Samuel_Baruffi_amazon_aurora_dsql) at Conf42 SRE 2025.
- Joe Karlsson on [data lakes](https://www.conf42.com/Cloud_Native_2021_Joe_Karlsson_save_the_world_data_lakes) at the same event.

[Watch the talk on YouTube](https://youtu.be/TbVJD1qUtQk).

## Watch the talk

[Save, Grow and Innovate using AWS Databases](https://www.conf42.com/Cloud_Native_2021_Akanksha_Sheoran_save_grow_innovate_databases) at Conf42 Cloud Native 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

# Keep your PostgreSQL, add a compute layer, call it distributed

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/sre2023/shard-postgres-without-replacing-it

In short: Trista Pan (SphereEx) at Conf42 SRE 2023 on turning existing PostgreSQL or MySQL into a sharded, highly available database on Kubernetes with ShardingSphere

When a single PostgreSQL instance runs out of road, the usual options are a new distributed database vendor or a cloud provider's one-stop product. Trista Pan, Co-founder & CTO at SphereEx and a PMC member of Apache ShardingSphere, used her [Conf42 SRE 2023 talk](https://www.conf42.com/Site_Reliability_Engineering_2023_Trista_Pan_achieve_scalability_availability_database_infrastructur) to pitch a third: keep the databases you trust as storage nodes, put Apache ShardingSphere in front as the computing layer, and get sharding, read/write splitting and failover without moving off MySQL or PostgreSQL.

It is a project talk from one of its maintainers, so expect ShardingSphere front and centre, with a demo on Kubernetes at the end.

## What does a database SRE actually measure?

Pan frames the problem through database reliability engineering, which she treats as a subset of SRE with one big difference: databases are stateful, so connections and persistence change the game. The SLIs from the DBRE literature (latency, throughput, availability, scalability, efficiency) are high level, so she lists the practical needs for a database on the cloud instead: large data to manage, efficient queries, data security, traffic governance, elastic scaling, backup and recovery, metrics, portability and out-of-the-box deployment.

Each maps to a technique: data sharding for scale, replicas with read/write splitting and a traffic strategy for availability and throughput, encryption for security, a monitoring stack, and Helm charts or operators on Kubernetes for deployment. End users care about none of it. They want the query answered, fast.

## How do you split compute from storage?

Distributed databases, she points out, tend to split into computing nodes that take client traffic and do the global query work, and storage nodes that persist data and compute locally. Her proposal is to let your existing PostgreSQL or MySQL clusters play the storage role, since they are already proven in production, and add ShardingSphere as the computing nodes. The two together behave as one distributed database.

The application stops caring which instance is the primary, which is a replica, or which shard holds a row. It sends queries to ShardingSphere, which routes them, rewrites them for the right shard, spreads reads across replicas, and notices when a PostgreSQL instance crashes so it stops sending queries there.

She also answers the worry that a young project might vanish or go closed source with community numbers: "It has been open source for six years and it's the Apache top level project and it's already received more than 400 contributors," Pan said at Conf42 SRE 2023, adding nearly 18k GitHub stars and close to 50 releases at the time.

## JDBC driver or proxy?

ShardingSphere comes in two clients. ShardingSphere-JDBC is a lightweight implementation of the JDBC interface for Java applications. ShardingSphere-Proxy is deployed on its own and acts as a database server, so applications in Go, Rust or anything else can use it. Both carry the same features: sharding, read/write splitting, data migration, encryption and masking, SQL audit, a SQL firewall and traffic governance.

Configuration happens through DistSQL, ShardingSphere's own SQL dialect for the distributed layer. In the demo, one statement creates a sharded `t_user` table keyed on the user id with a mod algorithm, splitting one logical table into four physical tables across two PostgreSQL groups. Another declares a write data source, read data sources and a random load balancing strategy across three replicas.

## What does the Kubernetes demo deploy?

The ShardingSphere on Cloud repository provides Helm charts and an operator. The demo deploys two PostgreSQL clusters of a primary and a replica each as storage nodes, two ShardingSphere-Proxy instances plus the governance center as computing nodes, registers the databases, creates the sharded table, inserts test data, previews how a SELECT will be routed, and runs it. The storage nodes can be RDS on AWS or Google Cloud, or PostgreSQL inside the cluster, which is her no-lock-in argument.

## Who should watch

DBAs moving toward DBRE, and platform engineers asked to run PostgreSQL on Kubernetes at a size one instance can't handle. If you want a vendor-neutral survey of distributed databases, this isn't it.

## Related Conf42 talks

- Trista Pan on [automatically sharding and scaling out databases on Kubernetes](https://www.conf42.com/Cloud_Native_2023_Trista_Pan_automatically_shard_scaleout_databases_kubernetes) at Conf42 Cloud Native 2023.
- Jan Karremans on [databases on Kubernetes](https://www.conf42.com/Cloud_Native_2024_Jan_Karremans_databases_kubernetes).
- Andrew Robinson on [fault isolation with shuffle sharding](https://www.conf42.com/Site_Reliability_Engineering_2021_Andrew_Robinson_fault_isolation_shuffle_sharding).

[Watch the talk on YouTube](https://youtu.be/ITLrpJzicPo).

## Watch the talk

[How to achieve the scalability, high availability, and elastic ability of your database infrastructure on Kubernetes](https://www.conf42.com/Site_Reliability_Engineering_2023_Trista_Pan_achieve_scalability_availability_database_infrastructur) at Conf42 Site Reliability Engineering 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

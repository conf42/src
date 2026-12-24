# Keep your Postgres, add a compute layer, call it distributed

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/cloud2023/shardingsphere-distributed-postgres-kubernetes

In short: Trista Pan (SphereEx) at Conf42 Cloud Native 2023 on turning existing PostgreSQL or MySQL into a sharded database with Apache ShardingSphere

You don't have to migrate to a new distributed database to get one. At Conf42 Cloud Native 2023, Trista Pan, Co-Founder and CTO of SphereEx and a PMC member of Apache ShardingSphere, shows how to treat your existing PostgreSQL, MySQL, SQL Server or Oracle instances as storage nodes and put ShardingSphere in front of them as the compute layer, deployed on Kubernetes with one Helm command.

It is an architecture talk for people who still love their monolithic database and are running out of room in it.

## Why not just pick a NewSQL database?

Pan sets the scene with big data's five Vs (value, veracity, volume, velocity, variety) and the usual split between OLAP, analysing large datasets quickly, and OLTP, many users writing transactions, which is where MySQL, PostgreSQL and Oracle live and where this talk stays.

The pressure is familiar. Services became microservices on Kubernetes that scale in and out; the database is still one machine, struggling with terabytes and petabytes. Distributed databases such as CockroachDB solve that if you start fresh. "But I guess most of us are still in the progress of the evolution, right?" Trista Pan said at Conf42 Cloud Native 2023. Most teams have years of PostgreSQL or MySQL, the tools and the DBAs who know them, and no appetite for overturning all of it.

## Where does the "distributed" part come from?

Her answer borrows the design most distributed databases already use: separate compute from storage. Your existing database instances become the storage nodes; they persist data and do local computing. What's missing is a global compute layer that knows where each row lives, and that's the role of Apache ShardingSphere.

The benefits on her slide: reuse the databases you have, upgrade at low cost, keep the mature ecosystem around them, gain SQL audit, traffic governance and elastic scaling, and avoid lock-in. It also helps with moving to the cloud gradually: storage can stay on premises or in RDS while the compute nodes run on Kubernetes.

ShardingSphere, an Apache top-level project open source for more than six years, comes in two flavours:

- **ShardingSphere-JDBC**, a lightweight driver that Java applications use through the standard JDBC interface.
- **ShardingSphere-Proxy**, a database proxy any application can connect to.

Both offer data sharding across instances, distributed transactions, read/write splitting (updates and deletes go to the primary, selects spread across replicas with random or round-robin strategies, no separate load balancer), and data masking and encryption: because the layer sits between application and database, it can encrypt on the way in and decrypt on the way out, so the database never stores plain text.

## What does a sharded table look like?

The demo design uses two PostgreSQL clusters, each a primary and a replica, deployed with the Bitnami chart, plus two ShardingSphere-Proxy compute nodes and a governance component, installed from the shardingsphere-on-cloud Helm charts. You register the PostgreSQL resources with the proxy, then create a sharding table in ShardingSphere's DistSQL dialect.

The example table `t_user` uses a hash-mod strategy on its sharding column to split into four physical tables spread over the two clusters. The application sees one logical table. The proxy parses each query, routes it to the shard that holds the rows, and sends selects to replicas, which is where the higher QPS comes from.

One caveat: Pan runs out of time before the live demo and leaves the eight steps on her slides (deploy, register, create the table, show metadata, insert, preview routing, run a select) to do yourself. The talk explains the design; the slides carry the commands.

## Who should watch

Teams with a large PostgreSQL or MySQL estate who are being asked to scale out without a rewrite, and platform engineers wondering how a database can live partly on Kubernetes. Pan gave related ShardingSphere talks at Conf42 Golang 2023 and SRE 2023 if you want more depth.

## Related Conf42 talks

- Trista Pan on [scalability and high availability for database infrastructure on Kubernetes](https://www.conf42.com/Site_Reliability_Engineering_2023_Trista_Pan_achieve_scalability_availability_database_infrastructur) at Conf42 SRE 2023.
- Natalie Pistunovich on [building a Kubernetes operator for a distributed database](https://www.conf42.com/Cloud_Native_2021_Natalie_Pistunovich_k8s_operator_distributed_database) at Conf42 Cloud Native 2021.
- Jan Karremans with the counterpoint, [Just don't do it: databases in Kubernetes](https://www.conf42.com/Cloud_Native_2024_Jan_Karremans_databases_kubernetes), at Conf42 Cloud Native 2024.

[Watch Trista Pan's talk](https://www.conf42.com/Cloud_Native_2023_Trista_Pan_automatically_shard_scaleout_databases_kubernetes)

[Watch the talk on YouTube](https://youtu.be/ndg5GT4j5Dk).

## Watch the talk

[Automatically shard and scale-out your traditional databases on Kubernetes for true digital transformation](https://www.conf42.com/Cloud_Native_2023_Trista_Pan_automatically_shard_scaleout_databases_kubernetes) at Conf42 Cloud Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

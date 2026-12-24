# Keep your Postgres, put a stateless sharding proxy on Kubernetes

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/golang2023/shardingsphere-proxy-postgres-kubernetes

In short: Trista Pan (SphereEx) at Conf42 Golang 2023 on turning existing PostgreSQL or MySQL into a distributed database with Apache ShardingSphere on Kubernetes

The usual answer to an overloaded Postgres is a migration to a new distributed database. At Conf42 Golang 2023, Trista Pan, co-founder and CTO of SphereEx and a PMC member of Apache ShardingSphere, argues for a cheaper route: keep your PostgreSQL or MySQL instances as the storage layer, and add a stateless computing layer, ShardingSphere-Proxy, that runs where Kubernetes is actually good, with stateless pods.

Honest scope: there is no Go code in this one. It is an architecture talk aimed at whoever owns the database your Go services talk to.

## Why are databases awkward on Kubernetes?

Kubernetes was built for stateless services. Databases add data persistence, primary/replica state management, and backup and restore to a point in time. These come on top of the monitoring, HA, deployment, scaling and security that every workload needs. Vendors who run their distributed databases on Kubernetes lean on PersistentVolumes, PersistentVolumeClaims and StorageClasses, StatefulSets and pod identity. It works, but it is the hard way.

Trista Pan said at Conf42 Golang 2023 that "Kubernetes currently is not so good to help you manage the stateful databases," and the rest of the design follows from that sentence.

## What is the trick?

Split the database the way distributed systems already do. She points to the high-level designs of systems like MongoDB and CockroachDB: computing nodes route and process queries, storage nodes persist data. If you accept that model, your existing Postgres or MySQL cluster can be the storage nodes, and you only need to add global computing nodes on top.

ShardingSphere-Proxy is that computing layer. It is stateless, so it belongs in Kubernetes. For storage you have two options: run PostgreSQL in the cluster too, or, as she recommends, keep using managed RDS from your cloud and point the proxy at it. Applications connect to the proxy with their standard database driver and see a single logical database, whatever language they are written in.

The benefits on her list: keep the databases you already run, upgrade to a distributed setup at low cost, gain SQL audit, traffic governance and elastic scaling, sidestep the stateful-on-Kubernetes headache, deploy out of the box, and avoid lock-in.

## What is Apache ShardingSphere?

An Apache top-level project, open source for five or six years at the time of the talk, whose own tagline is to "Transfer any monolithic databases into a distributed one." It comes in two forms. ShardingSphere-JDBC is a Java driver embedded in the application. ShardingSphere-Proxy is a standalone database proxy for any language, including Go. Either way you get data sharding, read/write splitting, distributed transactions, data encryption and masking, SQL audit and firewall rules, and elastic scale-out across MySQL, PostgreSQL, Oracle and SQL Server.

## How does a sharded query actually run?

You define tables with DistSQL, ShardingSphere's SQL dialect: instead of a plain `CREATE TABLE` you declare a sharding table rule. In her example the logical table `t_user` is backed by four physical tables spread across two PostgreSQL clusters, each with a primary and a replica. The application sees one table.

When a query arrives, the proxy works out which instances hold the rows, sends the query to one or more of them, and merges the partial results into the final result for the application.

## How do you deploy it?

The `apache/shardingsphere-on-cloud` repository provides Helm charts and an operator to deploy, scale in and scale out the proxy cluster. The demo, which she ran out of time to show live but documents step by step, goes like this:

1. Deploy two PostgreSQL clusters (primary plus replica) with the Bitnami Helm chart.
2. Deploy two ShardingSphere-Proxy nodes plus governance with the operator chart.
3. Register the PostgreSQL resources with the proxy.
4. Create the `t_user` sharding table.
5. Inspect the metadata.
6. Insert test data.
7. Preview the routing.
8. Run the select.

## Who should watch?

Platform and database engineers with a growing Postgres or MySQL fleet who want sharding without a rewrite, and teams weighing whether to move databases into Kubernetes at all. Go developers looking for code should pick another talk.

## Related Conf42 talks

- Trista Pan on [automatically sharding and scaling out databases on Kubernetes](https://www.conf42.com/Cloud_Native_2023_Trista_Pan_automatically_shard_scaleout_databases_kubernetes) at Conf42 Cloud Native 2023.
- Jan Karremans on [databases on Kubernetes](https://www.conf42.com/Cloud_Native_2024_Jan_Karremans_databases_kubernetes) at Conf42 Cloud Native 2024.
- Karthickram Vailraj on [sharding and replication](https://www.conf42.com/Platform_Engineering_2025_Karthickram_Vailraj_sharding_replication_database) at Conf42 Platform Engineering 2025.

[Watch Trista Pan's talk](https://www.conf42.com/Golang_2023_Trista_Pan_distributed_database_kubernetes_leveraging_monolithic_database)

[Watch the talk on YouTube](https://youtu.be/ueeS2C9d93k).

## Watch the talk

[Create the distributed database on Kubernetes leveraging your existing monolithic database](https://www.conf42.com/Golang_2023_Trista_Pan_distributed_database_kubernetes_leveraging_monolithic_database) at Conf42 Golang 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

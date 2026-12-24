# Turn the databases you already run into storage nodes

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/kubenative2022/shardingsphere-proxy-distributed-postgres-k8s

In short: Trista Pan (SphereEx) at Conf42 Kube Native 2022 on Apache ShardingSphere as a computing layer that shards and routes traffic to existing databases

The usual route to a distributed database is a migration. Trista Pan, Co-Founder and CTO of SphereEx, proposes skipping it: keep your MySQL or PostgreSQL cluster exactly as it is, treat each instance as a storage node, and put Apache ShardingSphere in front as the computing layer that shards data, splits reads from writes and governs traffic. At Conf42 Kube Native 2022 she walks through that architecture and how it deploys on Kubernetes with Helm and an operator.

It is an architecture talk. The ten-step demo is outlined at the end but not run live, so expect diagrams and reasoning rather than a terminal session.

## What problem is it solving?

Pan says the most common request from the ShardingSphere community is how to upgrade an existing monolithic MySQL, PostgreSQL, Oracle or SQL Server cluster into a sharded, distributed one, and then govern the traffic, because sharding makes the topology between applications, compute and storage complicated.

She lists the needs for a database on the cloud and pairs each with an answer: large data to manage and efficient queries (data sharding); traffic governance (high availability, read/write splitting, traffic strategies, SQL audit); elastic scaling (resharding for computing and storage nodes separately); and out-of-the-box deployment (Helm and an operator on Kubernetes).

## Compute and storage, pulled apart

The core idea is a reframing of what a database is. Every database has computing and storage. A monolithic database keeps both in one instance on one machine; a distributed one splits them and deploys them separately.

Trista Pan said at Conf42 Kube Native 2022: "So could we just regard such monolithic database as the storage nodes of a new distributed database system, right?"

No changes to the existing databases. ShardingSphere-Proxy pretends to be a MySQL or PostgreSQL server to the application and connects to the real instances behind it; a governance component keeps metadata in sync across proxies. Because compute and storage are split, they scale independently. More query load means more proxies; more data means more database instances, and ShardingSphere reshards the existing data across old and new nodes.

## How does one SQL statement travel?

The application talks only to the proxy. For a query, the proxy uses the sharding algorithm to find which databases hold the data, fetches from each, merges the partial results and returns one answer. On top of that it reads the statement type. SELECTs go to replicas by default (randomly or by another strategy you configure in YAML, or to primaries if you prefer). INSERT, UPDATE and other changes always go to the primary, which replicates them. The aim is to use both replica and primary capacity for throughput. If a primary crashes, ShardingSphere is aware of the database roles and reroutes traffic, though she notes that the availability of PostgreSQL or MySQL themselves still needs other tools.

ShardingSphere offers two clients: ShardingSphere-Proxy, used here, and ShardingSphere-JDBC, which does the same work inside a Java application.

## Where Kubernetes comes in

ShardingSphere ships Helm charts that deploy the proxy cluster in one command, and the ShardingSphere operator, which she describes as a DBA on Kubernetes: it keeps the proxies highly available and scales computing nodes in or out. For the demo outline, the PostgreSQL chart deploys two PostgreSQL clusters (primary plus replica each) as storage, then the operator, two proxies and governance. The steps go on to test the operator's high availability, register the PostgreSQL resources, create a sharded t_user table, insert data, preview the SELECT routing and run the query.

She also points to the project's community as a reason to trust it, with more than 400 contributors on GitHub at the time.

## Who should watch

Engineers with a monolithic MySQL or PostgreSQL that is outgrowing one primary, curious whether a proxy layer can buy sharding without a rewrite. The transcript-level detail is thin in places and there is no live demo, so pair it with the ShardingSphere docs; her follow-up talk below goes further on the Kubernetes side.

## Related Conf42 talks

- Trista Pan on [automatically sharding and scaling out databases on Kubernetes](https://www.conf42.com/Cloud_Native_2023_Trista_Pan_automatically_shard_scaleout_databases_kubernetes) at Conf42 Cloud Native 2023.
- Natalie Pistunovich on [a Kubernetes operator for a distributed database](https://www.conf42.com/Cloud_Native_2021_Natalie_Pistunovich_k8s_operator_distributed_database).
- Jan Karremans on [running databases on Kubernetes](https://www.conf42.com/Cloud_Native_2024_Jan_Karremans_databases_kubernetes).

[Watch Trista Pan's talk](https://www.conf42.com/Kube_Native_2022_Trista_Pan_oltp_computing_traffic_governance_aas)

[Watch the talk on YouTube](https://youtu.be/mv3I9V9I2Ls).

## Watch the talk

[Online OLTP computing and traffic governance as a service for true digital transformation](https://www.conf42.com/Kube_Native_2022_Trista_Pan_oltp_computing_traffic_governance_aas) at Conf42 Kube Native 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

# Sharding and encrypting PostgreSQL without touching the application

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/cloud2022/shardingsphere-sharding-encryption-postgresql

In short: Trista Pan (SphereEx) at Conf42 Cloud Native 2022 on putting Apache ShardingSphere Proxy in front of PostgreSQL to shard tables and encrypt columns

Your application sees one table called t_user with readable phone numbers. PostgreSQL sees four physical tables spread over two instances, with the phone column stored as ciphertext. At Conf42 Cloud Native 2022, Trista Pan, CTO and co-founder of SphereEx and an Apache Software Foundation member, showed how Apache ShardingSphere Proxy sits between the two and does the translation, so sharding and column encryption become configuration instead of application code.

It's a practical, architecture-first talk with the setup steps laid out, aimed at teams whose single primary-plus-replicas PostgreSQL cluster is starting to feel small.

## What problem is it solving?

She starts from the standard setup: one primary, one or more replicas for availability and read traffic. Modern apps want more from it: horizontal scale-out as the data grows, faster reads, elastic capacity, and sensitive fields encrypted and decrypted automatically. ShardingSphere's answer is a layer that turns an existing database into a distributed system and adds features around it: sharding, distributed transactions, SQL audit, a database gateway, and shadow databases for load testing.

The features are independent, which is the design idea she stresses most: "you can pick up some features and group these features into a complete new solution." Here, the pick is sharding plus encryption.

On the project itself, she cites over 15,000 GitHub stars, around 318 contributors, more than 14 releases and over five years as open source, mostly written in Java.

## Proxy or JDBC driver?

ShardingSphere comes as two clients:

- **ShardingSphere-Proxy** runs as its own server and speaks the PostgreSQL (or MySQL) protocol. You connect to it with psql or any admin tool as if it were a normal PostgreSQL instance. The proxy plus your PostgreSQL instances together form the distributed database.
- **ShardingSphere-JDBC** is a lightweight driver embedded in a Java application, deployed on the same machine. It implements most of the JDBC interface and works with PostgreSQL, MySQL, Oracle and SQL Server.

The demo uses the proxy.

## How does encryption work in the proxy?

The encryption case doesn't even need sharding: one application, one proxy, one PostgreSQL. Trista Pan said at Conf42 Cloud Native 2022, "So you cannot store the plain text into your postgresql, right?" The proxy encrypts the telephone column on write and stores ciphertext; on read it fetches the ciphertext, decrypts it and returns plain text. The application never handles keys or crypto calls.

She also sketches the database gateway: the proxy splits traffic between a primary and its replicas by weights you configure, acting like a load balancer that understands SQL.

## The setup, step by step

The combined demo has two PostgreSQL storage nodes, demo_ds_0 and demo_ds_1, behind one proxy. A logical t_user table maps to physical tables across both, with the phone column encrypted. The recipe:

1. Prepare the PostgreSQL storage nodes.
2. Deploy one or more proxies. You can cluster several for more compute; the demo uses one, set up from the quick start or SphereEx's one-command Python deployment tool, which also brings up the governance centre.
3. Log in to the proxy as you would to PostgreSQL.
4. Register the storage nodes as resources.
5. Create the sharding rule and the encrypt rule with DistSQL.
6. Create the tables.
7. Insert test rows.
8. Compare views.

DistSQL is ShardingSphere's own SQL dialect for managing the distributed layer. It looks like PostgreSQL SQL but creates sharding rules, encryption rules and distributed schemas, and reports cluster state (two storage nodes, one compute node, and their status). The proxy still accepts standard PostgreSQL SQL for everything else.

The payoff: select through the proxy and you see one t_user with readable phone numbers. Log in to a physical PostgreSQL node and there is no t_user at all, only the numbered physical tables, with the phone column as opaque strings. It's the database equivalent of a magician showing you both sides of the trick.

## Who should watch

PostgreSQL users who need scale-out or column-level encryption and don't want to rewrite the data access layer. She runs out of time before narrating the full test script, so have the ShardingSphere docs open alongside.

## Related Conf42 talks

- Trista Pan on [distributed databases on Kubernetes from monolithic ones](https://www.conf42.com/Golang_2023_Trista_Pan_distributed_database_kubernetes_leveraging_monolithic_database) at Conf42 Golang 2023.
- Trista Pan on [dynamic data masking and encryption for MySQL and PostgreSQL](https://www.conf42.com/Quantum_Computing_2023_Trista_Pan_dynamic_data_masking_encryption_mysql_postgresql).
- Denis Magda on [geo-distributed apps on global cloud infrastructure](https://www.conf42.com/Cloud_Native_2022_Denis_Magda_geodistributed_apps_global_cloud_infra_speed_compliance), at the same event.

[Watch Trista Pan's talk](https://www.conf42.com/Cloud_Native_2022_Trista_Pan_postgresql_distributed_secure_database_ecosystem)

[Watch the talk on YouTube](https://youtu.be/VplmXIbh6GU).

## Watch the talk

[PostgreSQL Distributed & Secure Database Ecosystem Building](https://www.conf42.com/Cloud_Native_2022_Trista_Pan_postgresql_distributed_secure_database_ecosystem) at Conf42 Cloud Native 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

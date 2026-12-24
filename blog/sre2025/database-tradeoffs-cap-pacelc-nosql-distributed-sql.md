# From Codd to ScyllaDB, every database step is a trade-off

Conf42 Blog, 2026-12-02. https://www.conf42.com/blog/sre2025/database-tradeoffs-cap-pacelc-nosql-distributed-sql

In short: Andrei Manakov of ShareChat at Conf42 SRE 2025 on CAP, PACELC, replication, sharding, tunable consistency and when relational is still the right call.

If you serve a thousand requests a second, Andrei Manakov's advice is to use a relational database and stop reading about CAP. At Conf42 SRE 2025, Andrei, Senior Staff Software Engineer at ShareChat working on ML infrastructure, walked through the history of databases from hierarchical stores to NoSQL and distributed SQL, and showed that every step up the scaling ladder buys capacity by giving up something specific.

It's a clear, well-ordered tour that works as a refresher for experienced engineers and a map for anyone choosing a datastore for the first time.

## The ladder before you distribute

Andrei starts with the hierarchical databases that preceded Codd's relational model, where apps were coupled to physical storage and renaming a field could break everything. Codd's model gave a formal foundation in set theory and logic, then SQL, ACID transactions and normalisation followed.

When internet-scale load arrived, teams climbed a ladder of cheaper fixes first:

- **Vertical scaling**: bigger box, same architecture, a hard ceiling.
- **Split by domain**: separate databases for loosely coupled areas, no distributed transactions needed.
- **Denormalise**: accept copies of data and skip transactions where losing a like on a post in a failure is fine.
- **Local caching**: fast reads in app memory, at the cost of stale data.

None of those get you past one server's limit of cores and memory. Distribution does, and that's where the theory bites.

## CAP is for bad days, PACELC is for every day

He explains CAP plainly: during a network partition, you choose between consistency and availability. Single-instance Postgres or MySQL is the classic case that simply assumes no partitions. The more useful model is PACELC, which adds that even with a healthy network you trade latency against consistency, because strong consistency means waiting for replicas to acknowledge.

Asked when to use a relational database, he answers almost always, unless the load is extreme. Add mirroring or replicas so it isn't a single point of failure, and you keep transactions, consistency and normalisation without thinking about CAP at all.

## Replication, sharding and the price of each

Read replicas give near-unlimited read scaling but introduce replication lag, so a user can write to the primary and read stale data from a replica, and writes still bottleneck on one primary. Sharding scales writes too, using hash-based, lookup-table, geographic or domain keys, but a failed shard makes part of the data unavailable, cross-shard transactions disappear, and a simple count becomes hard.

NoSQL flips the design process: start from the queries the app will run and model data to serve them. Distributed transactions with two-phase commit or Paxos and Raft are possible but slow, block on the slowest participant, and get stuck when the coordinator fails at the wrong moment. Distributed SQL tries to keep the familiar interface and transactions while sharding automatically, but schema design matters as much as ever, because joins across shards are slow.

## Tunable consistency, shown on ScyllaDB

The practical section uses Redis and ScyllaDB. Redis Cluster with sharding but no replicas favours consistency; add replicas and reads may be stale but availability improves. ScyllaDB, inspired by Cassandra, lets you set consistency per query: ALL waits for every replica (strong, slow, fails on any partition), ONE returns after a single ack (fast, possibly stale), and QUORUM waits for a majority as the middle ground. ALL is for payments and bank transfers; ONE suits feeds, ads and analytics.

He finishes with storage engines (B-trees for read-heavy work, LSM trees with bloom filters for write-heavy) and the trend of rewriting proven databases in C++ with a thread-per-core, shared-nothing design that removes lock contention.

## Who should watch

Engineers picking a database for a new service, and SREs who want a shared vocabulary with their data teams. The core message: there's no perfect database, only one that fits your trade-offs.

## Related Conf42 talks

- [Karthickram Vailraj on database sharding, replication and scale for fintech](https://www.conf42.com/Platform_Engineering_2025_Karthickram_Vailraj_sharding_replication_database).
- [Erez Berkner on what happens when DynamoDB explodes](https://www.conf42.com/Cloud_Native_2022_Erez_Berkner_dynamodb_explodes_guide).
- [Alparslan Avci on distributed transactions in a service mesh](https://www.conf42.com/Cloud_Native_2022_Alparslan_Avci_distributed_transactions_service_mesh).

[Watch Andrei Manakov's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Andrei_Manakov_tradeoffs_distributed_nosql) from [Conf42 SRE 2025](https://www.conf42.com/sre2025).

[Watch the talk on YouTube](https://youtu.be/rFjNVK4wvmM).

## Watch the talk

[Modern Database Architectures: From SQL to NoSQL and Distributed SQL](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Andrei_Manakov_tradeoffs_distributed_nosql) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

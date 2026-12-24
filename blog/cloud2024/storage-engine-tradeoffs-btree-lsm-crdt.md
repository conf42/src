# Pick the data structure first, the database second

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/cloud2024/storage-engine-tradeoffs-btree-lsm-crdt

In short: Santosh Nikhil Kumar (ByteDance) at Conf42 Cloud Native 2024 on B-trees vs LSM trees, quadtrees, secondary indexes and CRDTs as design trade-offs

Choosing between Postgres, RocksDB and Elasticsearch is really choosing between B-trees, LSM trees and inverted indexes. That is the thesis of Santosh Nikhil Kumar, Senior Software Engineer at ByteDance, at Conf42 Cloud Native 2024: you don't build storage engines from scratch, but you do need to know what is inside one to pick the right engine and tune it for your workload.

The talk is a tour of four design decisions: storage data structures, local versus global secondary indexes, conflict-free replicated data types (CRDTs), and inside-out versus outside-in system design. The abstract also promises security, pagination, caching and error handling; the session itself sticks to those four topics, so come for storage trade-offs rather than an API checklist.

## Which data structure fits which workload?

Each structure gets a real-world service to anchor it:

- **B-trees for email.** Mail services (on PostgreSQL in his example) need fast lookups and range queries, such as every email from one sender between two dates. A B-tree prunes everything outside the range, keeps disk I/O low on cheap disks, and gives O(log n) lookups, inserts and deletes.
- **Quadtrees for proximity.** Yelp-style "what's near me" search uses spatial indexing (MongoDB and PostGIS are his examples). Each node is a region split into four quadrants, dense areas subdivide further and sparse ones stay coarse.
- **LSM trees for write-heavy systems.** A digital wallet, HDFS and Kafka absorb heavy writes. RocksDB buffers writes in memory, flushes immutable sorted SSTables to disk, and compacts them in the background with a merge sort so reads don't have to scan every table. Buffer size, flush frequency and compaction thresholds are the tuning knobs.
- **Inverted indexes for search.** Map each word to the documents that contain it, so a query becomes a lookup rather than a scan.

## Local or global secondary index?

The second part is the most practical. His example: a book store partitioned by genre across Virginia, Seattle and Europe, and a query for all books by one author. With a local secondary index (partitioned by document), each partition indexes its own rows, so the query fans out to every partition and a microservice aggregates the results: scatter and gather, paid for in network calls and compute.

A global secondary index (partitioned by term) answers the cross-partition query directly, at the cost of maintaining a separate index across a large distributed system. "After all, everything in life is a trade off," Santosh Nikhil Kumar said at Conf42 Cloud Native 2024. His rule of thumb comes with two cases: a shopper browsing Sony products inside the electronics partition wants a local index; HR listing every manager in a company sharded by country wants a global one.

## CRDTs for multi-leader conflicts

Multi-leader replication buys availability, fault tolerance, write scalability and data close to users. It also buys conflicts. Two users rename the same Google Doc from A to B and from A to C on different leaders; when the leaders sync asynchronously, each finds a title it didn't expect. CRDTs, data types that merge concurrent edits deterministically, resolve that.

His code sample is a Java counter with an `AtomicInteger` and a merge method. Read it critically: the merge takes the maximum of the two values, so two leaders that each increment once merge to 1, not the 2 the printed comment expects. A correct grow-only counter keeps one count per leader and sums them. A small slip, and a good reminder that the merge function is the whole CRDT.

## Inside-out or outside-in?

The last section frames end-to-end design. Inside-out starts from the data model and pushes outward through data access classes, microservices and APIs to the UI: engineering-driven work like a monolith-to-microservices decomposition or a banking system built around accounts and transactions. Outside-in starts from user interactions and pulls inward: product-driven work like an e-commerce checkout.

## Who should watch

Engineers preparing for system design interviews or their first data-heavy architecture decisions. If you have read *Designing Data-Intensive Applications*, much of it will be familiar, and the secondary index section is the part worth your time.

## Related Conf42 talks

- Santosh Nikhil Kumar's own [advanced API design for data-intensive distributed systems](https://www.conf42.com/Python_2024_Santosh_Nikhil_Kumar_api_design_scalable_distributed_systems), the companion piece on the API side.
- Joe Karlsson (SingleStore) with [a gentle introduction to building data-intensive applications in Go](https://www.conf42.com/Golang_2022_Joe_Karlsson_dataintensive_applications).
- Purushotham Jinka (Citi Bank) on [partitioning and indexing for cloud-native systems](https://www.conf42.com/Cloud_Native_2026_Purushotham_Jinka_ai_llm_optimization).

[Watch Santosh Nikhil Kumar's talk](https://www.conf42.com/Cloud_Native_2024_Santosh_Nikhil_Kumar_architectural_largescale_data)

[Watch the talk on YouTube](https://youtu.be/Mu-jFhAPITA).

## Watch the talk

[Architectural Best Practices for Large-Scale Data Systems](https://www.conf42.com/Cloud_Native_2024_Santosh_Nikhil_Kumar_architectural_largescale_data) at Conf42 Cloud Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

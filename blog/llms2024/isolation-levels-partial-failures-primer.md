# Dirty reads, phantom reads and half-dead clusters, a primer

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/llms2024/isolation-levels-partial-failures-primer

In short: Santosh Nikhil Kumar (ByteDance) at Conf42 Large Language Models (LLMs) 2024 on isolation levels and replication against partial failures

A single machine either works or it does not; a distributed system can be mostly up and partly lying to you. At Conf42 Large Language Models (LLMs) 2024, Santosh Nikhil Kumar, Senior Software Engineer at ByteDance, gave a primer on the two non-functional problems that bite every large backend: how transaction isolation levels trade consistency against concurrency, and how replication keeps a system serving through partial failures.

One note on scope before you press play: despite the title, LLMs do not appear in the talk. It is a clear, beginner-friendly refresher on database isolation and replication, useful to anyone building the platforms that LLM services run on, but there is no model-specific material.

## The shop where everyone touches the same row

His example is an e-commerce platform. Two buyers view and purchase the same pair of gym gloves, a third buys a motorcycle helmet and an office chair, and the seller changes a price while all of this happens. Every action is a read or a write, run as a transaction, and the isolation level decides what locks are taken, how long read locks are held, and whether a reader blocks on a row being changed or sees the last committed version. In his definition, isolation is the degree to which a transaction must be isolated from data modifications made by other transactions.

## Three levels, three anomalies

He builds the levels up by the anomaly each one removes:

- **Read committed** stops dirty reads: transaction two cannot read the row transaction one changed until it commits, so it never sees data that is later rolled back. Locks are released as soon as the data is read, which keeps concurrency high and performance good. Non-repeatable and phantom reads remain.
- **Repeatable read** stops non-repeatable reads: if a transaction reads a row twice, nobody can change it in between, because the transaction holds locks on every row it references for its whole duration. Stronger consistency, at the price of contention, lower concurrency and more deadlock risk. Phantoms can still appear.
- **Snapshot isolation** stops phantom reads, where a range query (all players earning more than some amount) returns new rows the second time because another transaction inserted them. Committed versions are copied aside with version numbers, copy-on-write, and each transaction reads the snapshot as of its start. Readers never block writers and writers never block readers. The cost is storage for all those versions.

His slides rank snapshot isolation as the strongest of the three he covers; serializable isolation and the write-skew anomaly that snapshot isolation still allows are outside the talk, so treat it as a starting point rather than the full map.

## Partial failure is the distributed-systems tax

The second half covers partial failures: a subset of nodes fails while the rest carry on. On one computer, as he puts it, "It's zero or 100. There is nothing in between if it is a single computer." In a cluster you get node failures from hardware or software, and network partitions that split nodes into segments that cannot reach each other, with inconsistency, degraded performance or temporary unavailability as the symptoms.

His answer is replication, in six flavours:

- **Full replication**: every node has the whole dataset. High availability, expensive in storage and bandwidth.
- **Partial replication**: only the important or hot subsets are replicated, which demands careful partitioning.
- **Sharding**: horizontal partitions spread across nodes, so a node failure only affects its shard.
- **Replication chains**: each node replicates to its successor, which adds fault tolerance but also latency and complexity.
- **Primary-backup**: a primary serves requests and replicates asynchronously, so writes are not blocked, and a backup is promoted when the primary fails.
- **Quorum-based**: reads and writes coordinate across a quorum, giving strong consistency while tolerating some failed nodes.

## Who should watch

Developers moving from single-database apps to distributed backends, and anyone who wants the read-anomaly vocabulary straight before a design review. Experienced database engineers can skip it, and anyone looking for LLM-specific distributed-systems material will not find it here.

## Related Conf42 talks

- Santosh Nikhil Kumar on [API design for scalable, fault-tolerant distributed systems](https://www.conf42.com/Python_2024_Santosh_Nikhil_Kumar_api_design_scalable_distributed_systems) at Conf42 Python 2024.
- Santosh Nikhil Kumar on [architectural best practices for large-scale data systems](https://www.conf42.com/Cloud_Native_2024_Santosh_Nikhil_Kumar_architectural_largescale_data) at Conf42 Cloud Native 2024.
- Aleksei Popov on [the maze of complexity in distributed systems](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Aleksei_Popov_maze_complexity_distributed_systems) at Conf42 SRE 2024.

[Watch Santosh Nikhil Kumar's talk](https://www.conf42.com/Large_Language_Models_LLMs_2024_Santosh_Nikhil_Kumar_Isolation_levels_partial_failures)

[Watch the talk on YouTube](https://youtu.be/Fu6uaxwWVic).

## Watch the talk

[Isolation levels and partial failures in distributed systems with LLMs](https://www.conf42.com/Large_Language_Models_LLMs_2024_Santosh_Nikhil_Kumar_Isolation_levels_partial_failures) at Conf42 Large Language Models (LLMs) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

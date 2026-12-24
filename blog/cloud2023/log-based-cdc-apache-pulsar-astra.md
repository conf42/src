# Change data capture without polling, built on Apache Pulsar

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/cloud2023/log-based-cdc-apache-pulsar-astra

In short: Mary Grygleski (DataStax) at Conf42 Cloud Native 2023 on log-based change data capture with Apache Pulsar and why batch ETL can't keep up

If your downstream systems learn about database changes from a nightly batch job, they are always a day behind the truth. At Conf42 Cloud Native 2023, Mary Grygleski, Streaming Developer Advocate at DataStax, made the case for log-based change data capture (CDC) carried by Apache Pulsar: detect a change once, ship it as an event, and let a broker that separates compute from storage do the heavy lifting.

It is an introductory talk that starts from first principles, then lands on DataStax's own CDC for Astra DB, so expect a vendor tour in the second half.

## What is CDC actually for?

Grygleski frames CDC as four steps: detect changes in a source of truth (a database, a data lake, a warehouse), capture them, transform them (filter, map, enrich, sometimes remediate), and propagate them to downstream systems that become derived data sources. Before you groan that this is just ETL with a new hat: she spends a good chunk of the talk explaining why it isn't.

ETL, she argues, still has its place, but it is batch-shaped. Data gets bundled, shipped through transformation, then loaded, which eats network bandwidth, needs heavy setup and, in the enterprise flavour, expensive licences. "ETL traditionally is a very slow type of processing because it is synchronous in nature," Mary Grygleski said at Conf42 Cloud Native 2023.

## Why log-based beats polling and triggers

The talk walks through the usual ways of detecting a change. Polling with a SQL query on a timestamp column works, but you only find out as often as you poll. Database triggers tie you to one database's quirks and limitations. The preferred route is the transaction log.

Her example is small and clear: client one sets `x = 1`, client two sets `x = 2`. Both writes land in the transaction log in order, the CDC system replays them downstream in that same order, and a query against the target always returns the latest state, `x = 2`. No polling loop, and the ordering guarantee comes for free from the log. That ordering matters more than it sounds: she points out that a debit and a credit on the same account have to arrive in the order they happened, or your derived data is fiction.

## What a modern CDC system needs

Her checklist for a cloud native CDC pipeline: lean on resources (public cloud bills by usage), responsive, elastic enough to shrink and grow with traffic, and resilient when a node dies. For the messages themselves: guaranteed delivery (at least once or exactly once, defined properly), asynchronous and loosely coupled producers and consumers, pub/sub for scale, and preserved message order.

No single legacy system meets that list, so her pitch is to rethink the job: treat CDC as an event-driven problem.

## Where Apache Pulsar fits

Pulsar, created at Yahoo, donated to the Apache Software Foundation in 2016 and a top-level project since 2018, ticks most of those boxes by design. The points she leans on:

- **Compute and storage are separate.** Brokers are stateless; Apache BookKeeper stores the messages and Apache ZooKeeper holds cluster metadata. Scaling brokers doesn't mean rebalancing partitions.
- **Guaranteed delivery.** If a message reaches a Pulsar broker, it will be delivered to its intended target.
- **Pulsar Functions** handle the transform step inside the cluster, with no external dependencies.
- **Tiered storage** moves cold data off warm storage to cheaper places such as S3 or HDFS.
- **Multi-tenancy** and client libraries in Java, C#, Python and Go, plus community ones.

The slides add native geo-replication and four subscription modes (exclusive, failover, shared, key_shared), with a dig at Kafka's fit for queuing.

## The Astra DB part

The last section shows CDC for Astra DB, DataStax's managed Cassandra: create a database and a table, create a streaming tenant in Astra Streaming (managed Pulsar), enable CDC on the table, transform with Pulsar Functions and write to a sink. The documented example uses Elasticsearch as the sink. She runs short on time and points to the docs rather than walking through every step, and also mentions Luna Streaming for self-managed Pulsar on Kubernetes and the plain open source route on your laptop.

## Who should watch

Engineers who still move data around with batch jobs and want a clear mental model of log-based CDC, and anyone weighing Pulsar against Kafka for a streaming backbone. If you already run Debezium in production, the first half will be familiar ground.

## Related Conf42 talks

- Mary Grygleski's earlier [event streaming and processing with Apache Pulsar](https://www.conf42.com/Cloud_Native_2022_Mary_Grygleski_event_streaming_processing_apache_pulsar) at Conf42 Cloud Native 2022.
- Tim Spann on [Apache Pulsar development 101 with Python](https://www.conf42.com/Cloud_Native_2022_Tim_Spann_apache_pulsar_development_101_python).
- Natan Silnitsky on [migrating to multi-cluster managed Kafka with zero downtime](https://www.conf42.com/Cloud_Native_2022_Natan_Silnitsky_migrating_multi_cluster_managed_kafka_0_downtime).

[Watch Mary Grygleski's talk](https://www.conf42.com/Cloud_Native_2023_Mary_Grygleski_eventdriven_data_capture_pattern_apache_pulsar)

[Watch the talk on YouTube](https://youtu.be/p9Y3MryCyCc).

## Watch the talk

[Event-Driven Change Data Capture pattern using Apache Pulsar](https://www.conf42.com/Cloud_Native_2023_Mary_Grygleski_eventdriven_data_capture_pattern_apache_pulsar) at Conf42 Cloud Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

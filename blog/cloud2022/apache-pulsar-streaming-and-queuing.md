# Apache Pulsar does pub-sub and queues because storage moved out

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/cloud2022/apache-pulsar-streaming-and-queuing

In short: Mary Grygleski (DataStax) at Conf42 Cloud Native 2022 on event streaming basics and how Apache Pulsar's split of compute and storage fills Kafka's gaps

Most messaging systems pick a side: streaming or queuing. At Conf42 Cloud Native 2022, Mary Grygleski, Streaming Developer Advocate at DataStax and president of the Chicago Java Users Group, made the case that Apache Pulsar does both, and that the reason is architectural: its brokers keep no state, and Apache BookKeeper does the storage. It's a fundamentals-first talk that builds from what an event is up to where Pulsar beats Kafka, and where it doesn't.

## What counts as an event?

She goes to the dictionary, and not the first definition. Merriam-Webster's fourth sense calls an event a point in spacetime: three coordinates of place and one of time. That's how computing treats events too, occurrences pinned to a moment.

Her argument for event-driven systems is that they are closer to how people work. Synchronous HTTP is a walkie-talkie: one side talks, says over, and waits. Real conversation doesn't block.

From there, the vocabulary. Event stream processing acts on a continuous series of data points. Complex event processing (CEP) spots patterns in those streams as they arrive, for things like security monitoring. Event-driven means a sender publishes and whoever is interested subscribes; message-driven means sender and receiver already know each other's addresses. Batch processing still has its place, she says, for systems of record and big ML training sets.

## Pub-sub versus queues

Streaming, in her framing, is pub-sub: publishers send to a topic on a broker, subscribers opt in. Queuing is asynchronous service-to-service communication where messages wait first in, first out until one consumer processes and deletes them, which is how you buffer spiky workloads.

Kafka is the obvious comparison and she is fair to it. Mary Grygleski said at Conf42 Cloud Native 2022: "Kafka does its job perfectly well, but there are certain limitations."

## How Pulsar is built

Pulsar started at Yahoo, went to the Apache Software Foundation in 2016 and became a top-level project in 2018. The architecture has three parts:

- **Brokers** are stateless. They take messages from producers, dispatch them to consumers and handle topic partitioning, so scaling them is quick.
- **Apache BookKeeper** stores the log: write-ahead journals for fast, durable writes and ledgers for segment-based storage, with tunable ensemble size, write quorum and ack quorum. Her joke is that nobody likes doing the accounting, so Pulsar hands the bookkeeping to BookKeeper.
- **Apache ZooKeeper** keeps the cluster metadata and coordination, keeping order in the zoo.

On top: Pulsar Functions for lightweight in-cluster transformation, tiered storage that offloads ageing data to cold storage, multi-tenancy with tenants and namespaces (finance, marketing, engineering) and soft or hard isolation, built-in geo-replication, pluggable authentication and end-to-end encryption.

The four subscription types are where streaming and queuing meet: exclusive (one consumer), failover (one primary with a standby), shared (consumers split the messages, queue style) and key-shared (messages routed to consumers by key).

## So is it better than Kafka?

Her honest answer: "I wouldn't say it's like all better. Sometimes it depends on what your scenario is, right?" Her list of reasons to consider Pulsar: you need RabbitMQ-style queues and Kafka-style streams together, geo-replication should be easy, multi-tenancy is a must, you want to keep messages for a long time without offloading them to another system, and your own benchmarks show lower latency and higher throughput.

The Kafka pain points she names are about growth. Kafka's partition-centric storage means planning topics, partitions and brokers up front, rebalancing affects connected clients, and geo-replication through MirrorMaker is not ideal, which is why companies like Uber built their own. Pulsar's segment-centric storage in BookKeeper makes adding nodes less disruptive. She also positions Pulsar as a drop-in next to existing Kafka, JMS and RabbitMQ estates rather than a rip-and-replace.

## Who should watch

Engineers who know Kafka and want a clear picture of what Pulsar does differently, or anyone who wants the streaming vocabulary sorted out in one sitting. She runs out of time before the demo, and the close covers DataStax's Astra Streaming and Luna Streaming briefly.

## Related Conf42 talks

- Tim Spann's [Apache Pulsar development 101 with Python](https://www.conf42.com/Cloud_Native_2022_Tim_Spann_apache_pulsar_development_101_python), at the same event.
- Mary Grygleski on [event-driven data capture with Apache Pulsar](https://www.conf42.com/Cloud_Native_2023_Mary_Grygleski_eventdriven_data_capture_pattern_apache_pulsar) at Conf42 Cloud Native 2023.
- Natan Silnitsky on [migrating to multi-cluster managed Kafka with zero downtime](https://www.conf42.com/Cloud_Native_2022_Natan_Silnitsky_migrating_multi_cluster_managed_kafka_0_downtime).

[Watch Mary Grygleski's talk](https://www.conf42.com/Cloud_Native_2022_Mary_Grygleski_event_streaming_processing_apache_pulsar)

[Watch the talk on YouTube](https://youtu.be/WU2RencI2vI).

## Watch the talk

[Event Streaming and Processing with Apache Pulsar](https://www.conf42.com/Cloud_Native_2022_Mary_Grygleski_event_streaming_processing_apache_pulsar) at Conf42 Cloud Native 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

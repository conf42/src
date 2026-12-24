# Kafka or RabbitMQ? Apache Pulsar's pitch is both, in one broker

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/devops2024/pulsar-queue-and-stream-one-broker

In short: Julien Jakubowski (StreamNative) at Conf42 DevOps 2024 on Apache Pulsar as one platform for both work queues and data streaming, scaled by layer

Most event-driven stacks end up with two brokers: Kafka for the ordered, replayable streams and RabbitMQ for the work queues. At Conf42 DevOps 2024, Julien Jakubowski, developer advocate at StreamNative, makes the case for Apache Pulsar as one platform that covers both semantics, and spends most of the talk on why its split compute-and-storage architecture scales without partition rebalances.

Honest scope: StreamNative was founded by Pulsar's original creators and sells a managed Pulsar service, so this is an advocate's tour of Pulsar's features rather than a neutral bake-off. It is still a clear explanation of when you need a queue and when you need a stream.

## Queue or stream: what is the actual difference?

He separates the two cleanly. Data streaming means events processed in order, large ingestion volumes, retention, and big catch-up reads; think real-time analytics, fraud detection, ingestion. Kafka and Amazon Kinesis live here.

Message queuing is about decoupling task execution. His example is push notifications to Alice's and Bob's iPhones: nobody cares who gets theirs first. What you need is adding and removing workers on the fly, not blocking the queue when one consumer is busy or fails, redelivering failed messages later, and a dead letter queue for the undeliverable ones. That is RabbitMQ and Amazon SQS territory, and a streaming platform is not built for it.

Pulsar implements both. As he said at Conf42 DevOps 2024: "So you have only one SDK to learn as a developer and you have only one broker to manage in production."

## Scale by the bottleneck you actually have

The core of the talk is three levels of elasticity, each tied to a bottleneck:

- **Messages piling up in a topic** (the most common one): add consumers to a shared or key_shared subscription. With Kafka, adding an active consumer to a group means adding a partition on the broker side and rebalancing data, which he warns can cost performance or even cause downtime. Pulsar has no partitions to add, and key_shared keeps the ordering guarantee.
- **Too many producers, consumers or topics**: add broker nodes. Brokers are stateless; a new one takes load migrated from the others, connections move transparently, and no data moves.
- **Storage capacity**: add bookies, the Apache BookKeeper storage nodes. A new bookie gets new messages right away, with no rebalance to wait for.

All three scale back down too, which is where the infrastructure savings come from. For Kubernetes, StreamNative's operators define clusters as manifests, under a free-to-use community license.

## Durability, offload and geo-replication

Topics are made of segments spread across bookies, a different storage model from Kafka's partitions. With a replication factor of three, every segment sits on three bookies, so killing one loses nothing. Old segments can be offloaded to cheaper cloud storage; a consumer replaying a topic reads some messages from object storage and some from bookies without noticing. Geo-replication between regions is built in and bidirectional, mostly a matter of configuration.

## Can I keep my Kafka and RabbitMQ clients?

Multi-tenancy is native: tenants and namespaces let several teams share one cluster with isolated data. His line: "This is a built in feature." For existing estates, protocol handlers let Kafka, RabbitMQ and MQTT clients talk to Pulsar, so you do not rewrite thousands of lines of microservices to migrate.

The community numbers he quotes: more than 600 contributors, 10,000 Slack members and 1,000+ organisations using it. Pulsar started at Yahoo in 2012 as its cloud messaging service, went open source in 2016 and became a top-level Apache project in 2018.

## Who should watch

Teams running both Kafka and RabbitMQ and wondering whether they need two, and anyone who has scheduled a partition rebalance for a quiet Sunday. If you want benchmarks or failure stories from production, this talk points you to StreamNative's resources rather than showing them.

## Related Conf42 talks

- Mary Grygleski on [event streaming and processing with Apache Pulsar](https://www.conf42.com/Cloud_Native_2022_Mary_Grygleski_event_streaming_processing_apache_pulsar) at Conf42 Cloud Native 2022.
- Tim Spann on [Apache Pulsar development 101 with Python](https://www.conf42.com/Cloud_Native_2022_Tim_Spann_apache_pulsar_development_101_python) at Conf42 Cloud Native 2022.
- Mary Grygleski on [the event-driven data capture pattern with Pulsar](https://www.conf42.com/Cloud_Native_2023_Mary_Grygleski_eventdriven_data_capture_pattern_apache_pulsar) at Conf42 Cloud Native 2023.

[Watch Julien Jakubowski's talk](https://www.conf42.com/DevOps_2024_Julien_Jakubowski_right_messaging_platform_rabbitmq)

[Watch the talk on YouTube](https://youtu.be/mEV6yThWCCM).

## Watch the talk

[Choosing the Right Messaging Platform for Your Event-Driven Application: RabbitMQ, Kafka, or Pulsar?](https://www.conf42.com/DevOps_2024_Julien_Jakubowski_right_messaging_platform_rabbitmq) at Conf42 DevOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

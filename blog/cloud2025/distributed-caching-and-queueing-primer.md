# When one Redis isn't enough: a primer on caching and queues

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/cloud2025/distributed-caching-and-queueing-primer

In short: Wisdom Matthew of NALA at Conf42 Cloud Native 2025 explains distributed caching (sharding, replication, load balancing) and partitioned queues in the cloud.

The database becomes the bottleneck long before the code does. At Conf42 Cloud Native 2025, [Wisdom Matthew](https://www.conf42.com/Cloud_Native_2025_Wisdom_Matthew_distributed_caching_queueing), Senior Backend Engineer at NALA, gave a clear primer on the two tools most teams reach for next: a distributed cache to take reads off the database, and a distributed queue to take slow work off the request path.

It's a beginner-friendly talk and says so from the start ("for folks who are new to all of this"). Diagrams over code, and a good one to hand a junior engineer.

## Cache-aside, then scale the cache

Matthew starts from the plain setup: client, server, database. Under high traffic every request hits the database. A cache in front of it serves frequently accessed data from memory; on a miss, the server reads from the database, writes the result to the cache and returns it, so the next request is fast. Memory beats disk, which is the whole trick.

When one cache instance can't hold the load, you distribute it. He covers three strategies and skips consistent hashing for time, which is a fair trade in a short talk:

- **Sharding** splits data across nodes. His example is range-based: a cache router sends keys 1 to 1,000 to node A, 1,000 to 2,000 to node B. With a 5 GB limit per node, two extra nodes take you to 15 GB.
- **Replication** copies data across nodes for availability and read speed. His diagram is a geo setup: a primary takes writes and syncs to secondaries, and the router sends a reader in Africa to the African node and a reader in Europe to the European one.
- **Load balancing** spreads requests across synchronised nodes, typically round robin, so no single node is the hot spot.

His practical advice: use the strategy your caching system ships with rather than building it in the application. Redis Cluster does sharding and replication out of the box. Memcached is the simpler key-value option. Managed versions include Amazon ElastiCache, Google Cloud Memorystore and Azure Cache for Redis, and self-hosting is possible if you enjoy pager duty.

## Queues: say thanks now, send the receipt later

The queue example is an e-commerce order. You don't want the user waiting while a PDF receipt is compiled and emailed, so the order service publishes a message, a queue holds it, and an email service consumes it when it's ready. Consumers subscribe to the topics they care about. One honest detail worth keeping: most queues aim for first in, first out, but the ordering isn't always guaranteed, so don't build on it blindly.

## Partitions are how queues scale

A single queue becomes its own bottleneck. Distributed queuing puts a broker in front of several partitions; producers publish to the broker, which decides which partition gets each message and how consumers receive it. Need more throughput, add partitions. He names Apache Kafka for high-throughput streaming, RabbitMQ for mature, complex routing, and NATS as the lightweight, low-latency option popular in cloud native stacks, plus managed services in Amazon SQS, Google Cloud Pub/Sub and Azure Service Bus. Same advice as for caching: let the broker manage partitions unless it truly can't meet your needs.

## Who should watch

Backend developers who have used Redis as a single box and are about to need more, and anyone who wants a crisp mental model before reading the Kafka or Redis Cluster docs. Experienced distributed-systems engineers will find nothing new, by design.

## Related Conf42 talks

- [Architectural Caching Patterns for Kubernetes](https://www.conf42.com/Cloud_Native_2021_Rafal_Leszko_architectural_caching_patterns_kubernetes) by Rafal Leszko at Conf42 Cloud Native 2021.
- [Choosing the Right Messaging Platform: RabbitMQ, Kafka, or Pulsar?](https://www.conf42.com/DevOps_2024_Julien_Jakubowski_right_messaging_platform_rabbitmq) by Julien Jakubowski at Conf42 DevOps 2024.
- [NATS: The Cloud-Native Challenger to Kafka's Messaging Throne](https://www.conf42.com/Kube_Native_2024_Mohamed_Moussaoui_nats_cloudnative_kafka) by Mohamed Moussaoui at Conf42 Kube Native 2024.

[Watch Wisdom Matthew's talk](https://www.conf42.com/Cloud_Native_2025_Wisdom_Matthew_distributed_caching_queueing) or the [YouTube recording](https://youtu.be/9Bzj3ItW1qw).

## Watch the talk

[Distributed Caching & Queueing in the Cloud](https://www.conf42.com/Cloud_Native_2025_Wisdom_Matthew_distributed_caching_queueing) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

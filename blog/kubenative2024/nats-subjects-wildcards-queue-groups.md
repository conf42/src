# NATS in one CLI session - subjects, wildcards and free load balancing

Conf42 Blog, 2026-12-11. https://www.conf42.com/blog/kubenative2024/nats-subjects-wildcards-queue-groups

In short: Mohamed Moussaoui (Amadeus) at Conf42 Kube Native 2024 on NATS and JetStream as a simpler cloud-native messaging layer, shown live from the NATS CLI

NATS gets you publish-subscribe, request-reply and load balancing out of a single binary you can start with one command. At Conf42 Kube Native 2024, Mohamed Moussaoui, Java Software Developer at Amadeus, makes the case for NATS as the cloud-native challenger to Kafka, tours what NATS Core and JetStream offer, and then demos the core patterns live from the NATS CLI.

Set expectations right: this is a compact introduction, and despite the title there is no head-to-head benchmark against Kafka. What you get is a clear map of NATS features and a demo that makes subject-based messaging click in a few minutes.

## Why look past Kafka at all?

Moussaoui opens with a smart city: a weather station reports 30 degrees in the city centre, a weather app pushes sunscreen reminders, and smart thermostats ask about the power grid before cranking up the cooling. Kafka, RabbitMQ and Apache Pulsar all handle this kind of traffic. His argument is about what they cost to run: infrastructure complexity that grows with scale, resource-hungry scaling, and the work of keeping delivery reliable through network failures and node outages.

NATS is pitched as the answer to those three: easy to deploy, with authentication and encryption built in, and able to handle millions of messages per second. It is designed for cloud-native apps, IoT and microservices, and to run from the cloud out to the edge.

## Subjects are a tree, and wildcards do the routing

Everything in NATS builds on pub-sub over subjects, which are hierarchical names separated by dots: `time`, `time.eu`, `time.eu.paris`. A publisher sends to exactly one subject. Subscribers get the flexibility through two wildcards: `*` matches a single token (`time.eu.*` catches Paris and Madrid), and `>` matches one or more tokens (`time.>` catches everything under `time`).

On top of pub-sub sit request-reply, queue groups for load balancing across subscribers, and clustering that uses a gossip protocol for server discovery and Raft for leader election.

## What does JetStream add?

JetStream is the persistence layer, and Moussaoui shows it is a flag away: start the server with JetStream enabled or switch it on in the config file. It brings stored and replayable messages, replay policies (a consumer can receive stored messages at their original publication rate instead of as fast as possible), retention by time, message count or size, and work-queue streams for distributing tasks.

Two features make NATS more than a broker. A key-value store on top of streams, with expiry and atomic compare-and-swap, which he says can replace Redis in many scenarios: configuration, distributed locks, simple caches. And an object store for large files, with metadata and versioning. Security covers TLS, NKey authentication, JWT authorisation and multi-tenancy through accounts that each get their own subject space.

The feature he singles out is decoupled flow control. "If you have a slow consumer, it doesn't impact your producers or other consumers," Mohamed Moussaoui said at Conf42 Kube Native 2024. That lets a consumer replay history and then switch to live processing without anyone else noticing.

## The demo: smart city over the CLI

The demo keeps to NATS Core. `nats server run` starts a local server. A subscriber listens on a Casablanca zone-one temperature subject, a publish of `26` arrives, then a second subscriber uses `*` to hear every zone in Casablanca and a third uses `>` to hear every city. Publishing to Rabat, then to Casablanca, shows exactly which subscribers wake up for which message.

Queue groups are the satisfying bit. Three subscribers join the same queue, a publisher sends a message every second, and the messages spread evenly across the three. Kill one and the other two pick up the rest, with no consumer group rebalancing to wait for. The request-reply demo then shows that a request is just a publish with a reply-to inbox subject, visible to anyone subscribed to everything.

## Who should watch

Developers who have only seen Kafka and want a quick feel for subject-based messaging, and teams choosing a messaging layer for microservices, IoT or edge deployments. Kafka veterans looking for throughput numbers or a migration story will need to look elsewhere; the official NATS docs are the next stop after this.

## Related Conf42 talks

- Bobur Umurzokov on [streaming pipelines with no JVM and no Kafka](https://www.conf42.com/Kube_Native_2024_Bobur_Umurzokov_jvm_kafka_streaming_data), at the same event.
- Julien Jakubowski on [choosing the right messaging platform with RabbitMQ](https://www.conf42.com/DevOps_2024_Julien_Jakubowski_right_messaging_platform_rabbitmq) at Conf42 DevOps 2024.
- Tim Spann on [real-time Apache Pulsar apps on Kubernetes](https://www.conf42.com/Kube_Native_2022_Tim_Spann_realtime_pulsar_apps_k8) at Conf42 Kube Native 2022.

[Watch Mohamed Moussaoui's talk](https://www.conf42.com/Kube_Native_2024_Mohamed_Moussaoui_nats_cloudnative_kafka)

[Watch the talk on YouTube](https://youtu.be/5eBML5Djhr4).

## Watch the talk

[NATS: The Cloud-Native Challenger to Kafka's Messaging Throne](https://www.conf42.com/Kube_Native_2024_Mohamed_Moussaoui_nats_cloudnative_kafka) at Conf42 Kube Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

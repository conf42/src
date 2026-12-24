# Adding Kafka doesn't make your system reactive

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/enterprise2021/kafka-alone-wont-make-you-reactive

In short: Grace Jansen (IBM) at Conf42 Enterprise Software 2021 on why Kafka alone isn't reactive, and the acks, offset and partition settings that make it so

Put Apache Kafka in the middle of your microservices and you have an event backbone, not a reactive system. At Conf42 Enterprise Software 2021, Grace Jansen, developer advocate at IBM, uses a coffee shop to show where a Kafka-based app still blocks, then walks through the Kafka settings and reactive frameworks that make it non-blocking end to end.

## Why isn't Kafka enough?

The demo starts with coffee lovers ordering over HTTP from a coffee shop that calls a barista over HTTP. Every customer waits at the till until their drink is made. Put an event backbone between shop and barista, add a board that announces finished orders, and customers can sit down after ordering. Better, but the usual next thought is that using Kafka makes you non-blocking and highly responsive by default, and that's where she pushes back.

"Kafka is a great tool, but it isn't enough just to have a good tool shove it in," Grace Jansen said at Conf42 Enterprise Software 2021.

An influx of customers leaves one barista with a growing backlog. A full serving table (her stand-in for a slow downstream service) leaves the barista stuck holding coffees. Neither failure is fixed by the backbone itself.

## The Reactive Manifesto, one coffee at a time

She maps each failure to a trait from the 2013 Reactive Manifesto. Message-driven communication decouples components (version 1.0 said event-driven; Kafka itself talks about records, which covers both). Elasticity means scaling baristas up and back down, which is why "scalable" was renamed. Resilience means circuit breakers or back-pressure when the serving table is full. Responsiveness is what you get when the other three are in place.

Then she covers the layers you have to make reactive. Between services: patterns like CQRS, circuit breakers, sagas and back-pressure. Inside services: reactive programming with futures, libraries like RxJava and SmallRye Mutiny, and the Reactive Streams specification. And the Kafka configuration itself.

## Which Kafka settings decide resilience?

Kafka brings resilience out of the box. Consumers don't delete records, so a consumer can re-read after a crash. Partitions are replicated across brokers (a cluster usually has at least three), and if the leader dies a follower is elected automatically. The settings are where you can still lose data:

- **Producer delivery**: at most once gives throughput and may lose messages; at least once guarantees delivery but may duplicate.
- **acks**: 0 means no acknowledgement; 1 means the leader has it but followers may not; all waits for every replica. Only all is fully resilient.
- **Retries**: needed when acks time out, but think about what retries do to ordering.
- **Offset commits**: this is the best barista story. With auto-commit on a timer, the barista commits the coffee order, trips, spills it, restarts at the cappuccino, and the customer's coffee is gone for good. With a manual commit after serving, the restarted barista starts again at the coffee and no order is lost.

## Partitions decide how far consumers scale

Producers scale because a topic's partitions spread across brokers. Consumers scale through consumer groups, and the rule is one partition to one consumer within a group, which is how Kafka keeps per-partition ordering and avoids double reads. Three partitions and four consumers in one group leaves one consumer idle: handy as a spare, wasteful otherwise. You can add partitions later, but ordering is only guaranteed while the partition count stays the same, and more partitions make leader elections heavier. Plan the count up front.

## Reactive frameworks for Kafka

The plain Java producer and consumer clients aren't built for reactive systems, so she compares three alternatives: the Alpakka Kafka connector (Akka Streams and the actor model, a mindset shift if you think in microservices), MicroProfile Reactive Messaging (`@Incoming` and `@Outgoing` annotations joined by channels, with connectors that depend on the implementation), and Eclipse Vert.x (a polyglot event-loop toolkit). Her team converted an open-source Kafka test app to Vert.x, and start/stop from a websocket went from what she called a threading nightmare to simple pause and resume. A live lab closes the talk: two MicroProfile microservices exchanging system load over Kafka.

## Who should watch

Java developers who already have Kafka in the architecture diagram and want to know if they are actually non-blocking end to end. The acks and offset section alone is worth it before your next incident review.

## Related Conf42 talks

- Bogdan Sucaciu on [event-driven architectures with Apache Kafka](https://www.conf42.com/Enterprise_Software_2021_Bogdan_Sucaciu_event_driven_architectures_apache_kafka) at the same event.
- Nicolas Frankel on [going from imperative to reactive](https://www.conf42.com/Enterprise_Software_2021_Nicolas_Frankel_imperative_reactive).
- Natan Silnitsky on [migrating to multi-cluster managed Kafka with zero downtime](https://www.conf42.com/Cloud_Native_2022_Natan_Silnitsky_migrating_multi_cluster_managed_kafka_0_downtime).

[Watch Grace Jansen's talk](https://www.conf42.com/Enterprise_Software_2021_Grace_Jansen_event_driven_world)

[Watch the talk on YouTube](https://youtu.be/0GJpApGGF4U).

## Watch the talk

[Reacting to an Event-Driven World](https://www.conf42.com/Enterprise_Software_2021_Grace_Jansen_event_driven_world) at Conf42 Enterprise Software 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

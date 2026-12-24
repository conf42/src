# Notification systems that survive a flash sale

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/golang2025/notification-systems-millisecond-latency

In short: Ankita Kamat of Microsoft at Conf42 Golang 2025 on scaling notifications with events, Kafka and RabbitMQ, sharding, adaptive rate limits and three cache tiers.

Nobody praises a push notification that arrives on time, but everyone notices the bank alert that shows up an hour late. At Conf42 Golang 2025, Ankita Kamat of Microsoft walked through the architecture of real-time notification systems at very large scale, from event-driven microservices and message brokers to sharding, adaptive rate limiting and a three-tier cache, with the goal of keeping delivery in the low milliseconds when traffic spikes.

It's a broad systems-design tour rather than a Go-specific talk: Go appears as the language for the performance-critical pieces, next to Node.js for delivery and Python for analytics.

## Before you optimise, survive

Ankita opens with the scale challenge. She cites Facebook at around 8 billion notifications a day, close to a hundred thousand a second, with latency targets under 75 milliseconds. Then come the spikes: breaking news, a celebrity livestream, a flash sale, traffic several times above baseline. Her design rule is to build for five to ten times the expected peak, because the peak you planned for is never the one you get.

## Events in, brokers in the middle

The architecture splits notifications into small services: user preferences, device tokens, queueing, sending. Each deploys and scales on its own, so the delivery service can grow during a campaign without dragging the rest along. Services emit events instead of calling each other; when someone likes a photo, the app fires an event and the notification system picks it up in the background.

For the broker she draws a clear line. Kafka for high-throughput ingestion, RabbitMQ for rich routing with topic routing, conditional delivery and priority queues. Many systems run both, Kafka taking events in and RabbitMQ deciding where they go.

## Failure is a certainty, so contain it

The resiliency section covers circuit breakers and retries with exponential backoff plus jitter, so a recovering service isn't flattened by every client retrying at once (the thundering herd). The point isn't to avoid failure but to shrink its blast radius and degrade gracefully.

## Shard by more than one key

The sharding section is the most practical part. Ankita layers four strategies:

- **By user**, so one user's notifications stay ordered, which matters for security alerts and messaging.
- **By geography**, routing European users to an EU cluster and US users to a US one to cut round trips.
- **By time**, keeping today's messages hot and archives on cheaper storage.
- **By function**, so a suspicious-login alert never queues behind a promotional banner.

## Rate limits that read the room

Static rate limits don't fit spiky systems, so she describes adaptive ones: watch CPU, memory, request latency, queue depth and downstream success rates; derive a soft ceiling from history (for instance where a service has degraded before); anticipate recurring bursts like a weekly Friday-evening spike. Under pressure, throttle ingress, put 2FA codes and alerts first, and drop newsletters if you must. A closed feedback loop on retries, latency and drop counts tunes the limits over time.

## Three caches, one source of truth

The caching hierarchy is L1 in-process memory for hot data like templates and flags, L2 a distributed cache such as Redis or Memcached for device tokens and rate-limit metadata with per-key TTLs, and L3 the database (PostgreSQL, Cosmos DB, Cassandra) as fallback. She reports offloading 95% of reads from the database this way. The talk ends on engagement: timing, personalisation, frequency caps and cross-channel fallback, such as following an unseen push with an email.

## Who should watch

Engineers designing anything fan-out shaped: notifications, alerts, webhooks, activity feeds. It's a solid checklist talk; seniors will know the individual patterns, but the way the four sharding strategies and adaptive rate limiting fit together is worth the time.

## Related Conf42 talks

- [Ankita Kamat on combining machine learning with high-performance notification architecture](https://www.conf42.com/Machine_Learning_2025_Ankita_Kamat_intelligent_notification_systems), her follow-up on the engagement side.
- [Lorna Mitchell on going big with Apache Kafka in Go](https://www.conf42.com/Golang_2021_Lorna_Mitchell_go_big_apache_kafka_open_source).
- [Ivan Lemeshev on making a service resilient to traffic spikes](https://www.conf42.com/Golang_2024_Ivan_Lemeshev_resilient_traffic_spikes).

[Watch Ankita Kamat's talk](https://www.conf42.com/Golang_2025_Ankita_Kamat_notification_latency_scaling)

[Watch the talk on YouTube](https://youtu.be/uCn2dcDKvAM).

## Watch the talk

[Engineering Golang-Powered Notification Systems: Scaling to Millions While Preserving Millisecond Latency](https://www.conf42.com/Golang_2025_Ankita_Kamat_notification_latency_scaling) at Conf42 Golang 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

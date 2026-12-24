# Notifications that know when, where and whether to arrive

Conf42 Blog, 2026-11-29. https://www.conf42.com/blog/ml2025/notifications-that-know-when-to-arrive

In short: Microsoft's Ankita Kamat at Conf42 Machine Learning 2025 on ML filtering, send-time prediction and adaptive throttling for notifications at scale.

The cheapest notification is the one you decide not to send. Ankita Kamat, Senior Software Engineer at Microsoft, built her Conf42 Machine Learning 2025 talk around that idea: a high-throughput notification platform where ML decides whether a message is worth sending, which channel it goes to, and what hour it lands, so that pings become engagement instead of uninstalls.

## The plumbing comes first

Kamat starts with the infrastructure, because no model saves a system that drops messages on Black Friday. Her architecture is microservices on Kubernetes (event receivers such as a Kafka consumer, a router, channel adapters for push, email and SMS, and analytics pipelines), autoscaled on queue length, talking gRPC and Protobuf internally, built around CQRS and event sourcing. An enrichment layer pulls user preferences, location and history from Redis.

Her broker comparison is practical: Kafka for durable high-volume ingestion, RabbitMQ for complex routing and dead-letter queues, Redis Streams for low-latency fire-and-forget pushes, Pulsar for geo-replication and backlogs, and often Kafka plus Redis Streams together. Resilience comes from readiness and liveness probes, circuit breakers, active-active geo-distributed clusters and periodic chaos tests with Gremlin.

## Should this message exist at all?

The ML layer starts with smart filtering: a binary classifier (XGBoost or LightGBM) trained on opened, clicked, dismissed and ignored outcomes, with features like message type, device, region, historical responsiveness and time of day. Only messages scoring above a threshold for that user get delivered. Then comes personalised content with template-based or fine-tuned language models, and a closed feedback loop where every click, mute and dismissal becomes a label for daily retraining, with new models shadowed against production first.

## Timing is the multiplier

The section on predictive delivery timing is the best part. Engagement logs are clustered with K-means plus dynamic time warping, or DBSCAN, revealing cohorts such as office workers who open at lunch, students in the evening and parents late at night. A gradient-boosting or LSTM model then produces an hourly heat map of open likelihood for the next 24 to 48 hours, and a lightweight scheduler enqueues each message at its best predicted slot, with a fallback to the second-best slot if it goes unread.

Kamat reports open rates up by as much as 35%, engagement up 45% and mute and uninstall rates down 18% compared with random delivery windows. She adds the operational caveats that matter: make scheduled messages idempotent with TTLs, add jitter to avoid notification storms, and combine timing with adaptive rate limiting so a user who keeps dismissing a category hears from it less often.

## The cart-abandonment case

Her e-commerce case study replaced a nightly batch email (around 4% open rate) with real-time events, a model predicting purchase intent within one to three hours, and personalised subject lines. The result she reports: 42% more recovered carts, 28% fewer messages sent and 37% higher click-through. Fewer messages and more revenue is the whole argument in one line.

## Who should watch

Backend engineers who own a notification or messaging service, and ML engineers asked to "improve engagement" without drowning users. It covers both the systems and the models, which is rarer than it should be.

## Related Conf42 talks

- Ankita Kamat on [Go-powered notification systems at millisecond latency](https://www.conf42.com/Golang_2025_Ankita_Kamat_notification_latency_scaling), the infrastructure side of the same story.
- Murthy Chandrapaty and Chakravarthy Kalva (Adobe) on [going beyond send-time optimisation in B2C marketing](https://www.conf42.com/Machine_Learning_2026_Murthy_Chandrapaty_Chakravarthy_Kalva_decisioning_b2c_marketing).
- Attila Toth (ScyllaDB) on [the infrastructure behind real-time "For You" personalisation](https://www.conf42.com/Platform_Engineering_2026_Attila_Toth_personalization_infra_pages).

[Watch Ankita Kamat's talk](https://www.conf42.com/Machine_Learning_2025_Ankita_Kamat_intelligent_notification_systems)

[Watch the talk on YouTube](https://youtu.be/fdVl3L6Vf0w).

## Watch the talk

[Intelligent Notification Systems at Scale: Combining Machine Learning with High-Performance Architecture](https://www.conf42.com/Machine_Learning_2025_Ankita_Kamat_intelligent_notification_systems) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

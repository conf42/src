# Event-driven architecture as a fault-tolerance strategy

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/chaos2025/event-driven-architecture-fault-tolerance

In short: Muhammad Rizwan of Procode at Conf42 Chaos Engineering 2025 on decoupling with events, .NET and Azure tooling, and taming ordering and consistency.

If services don't call each other directly, one of them going down can't take the others with it. That's the resilience pitch behind event-driven architecture, and at Conf42 Chaos Engineering 2025 [Muhammad Rizwan](https://www.conf42.com/Chaos_Engineering_2025_Muhammad_Rizwan_architecture_systems_event), Software Engineer at Procode, walked through its principles, its costs and the .NET and Azure tools he uses, drawing on a real-time vehicle tracking system he built.

It's a structured overview for engineers new to EDA, with a bias toward the Microsoft ecosystem.

## Producers, brokers, consumers

Rizwan starts with the three moving parts. Producers emit events when something happens, such as a user clicking Buy Now. Brokers route them: Apache Kafka, Azure Event Grid and other message queues. Consumers react, for example by sending an email or push notification.

Three principles follow. **Decoupling**: payment and order fulfilment can run independently, so a failure in one doesn't cascade. **Asynchronous communication**: nobody blocks waiting for a response. **Real-time responsiveness**: react to a back-in-stock event or a live dashboard update the moment it happens.

## Fault tolerance you can explain to a product manager

His airline example is the one to borrow. If the payment service has problems, users can still browse flights and fill their carts, because nothing upstream is synchronously waiting on payments. Add horizontal scaling (new consumer instances when load grows) and independent deploys per service, and you get the scalability and modularity arguments for free.

His vehicle tracking system shows the pattern end to end: vehicles send location updates as events, the broker processes them and routes them to the right consumers, and when critical conditions are met, alerts go out by SMS or phone call.

## The bill comes due in debugging

Rizwan is upfront about the costs, which is the most useful part of the talk:

- **Event ordering and dependencies.** Asynchronous events arrive whenever they like. Getting the sequence right needs choreography or saga patterns.
- **Debugging and tracing.** A request no longer has a single path to follow. He recommends distributed tracing with OpenTelemetry or Jaeger, plus logs and metrics integrated from the start.
- **Data consistency.** ACID transactions give way to eventual consistency, so design for temporary disagreement between services and use compensating transactions when things need undoing.

His mitigations: event choreography and event sourcing for workflows, distributed tracing, and idempotent handlers so a duplicated event doesn't charge a customer twice. That last one is the cheapest insurance in distributed systems.

## The .NET and Azure toolbox

For .NET teams he lists Azure Event Grid for event routing between Azure services and third parties, Azure Service Bus for reliable delivery with queues, topics and subscriptions, MassTransit as a .NET-specific distributed messaging framework, plus Kafka for high-throughput streaming and RabbitMQ as a lightweight broker for microservice chatter.

## Keeping it affordable

Cost tips close the technical part: batch non-critical events instead of processing each instantly, autoscale consumers with serverless platforms like Azure Functions or AWS Lambda, and filter unneeded events at the broker (Kafka topic partitioning, Event Grid filters) before they burn compute. He ends with trends: AI in event processing such as instant fraud flags, more serverless EDA, and governance (event catalogues, schema registries) to stop event sprawl.

## Who should watch

.NET and Azure developers evaluating EDA for a new system, and teams who've adopted queues without a plan for ordering, idempotency and tracing. Seasoned distributed-systems engineers will recognise every point; the value is the clear structure.

## Related Conf42 talks

- [So You Want To Build An Event Driven System?](https://www.conf42.com/Cloud_Native_2024_James_Eastham_event_driven_system) by James Eastham at Conf42 Cloud Native 2024.
- [An Introduction to Saga Pattern for Distributed Transactions](https://www.conf42.com/Cloud_Native_2023_Dmitry_Khorev_saga_pattern_distributed_transactions) by Dmitry Khorev at Conf42 Cloud Native 2023, for the consistency problem in depth.

[Watch Muhammad Rizwan's talk](https://www.conf42.com/Chaos_Engineering_2025_Muhammad_Rizwan_architecture_systems_event) or the [YouTube recording](https://youtu.be/m4CLl-LD4g0).

## Watch the talk

[Mastering Event-Driven Architecture for Resilient and Fault-Tolerant Systems](https://www.conf42.com/Chaos_Engineering_2025_Muhammad_Rizwan_architecture_systems_event) at Conf42 Chaos Engineering 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

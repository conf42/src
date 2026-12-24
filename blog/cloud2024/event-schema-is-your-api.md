# In an event-driven system, the event schema is your API

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/cloud2024/event-schema-is-your-api

In short: James Eastham (AWS) at Conf42 Cloud Native 2024 on business events, sparse vs fat events, versioning with CloudEvents and embracing eventual consistency

Swapping HTTP calls for a message bus does not make a system event-driven, and it can leave you more coupled than before. At Conf42 Cloud Native 2024, James Eastham, Senior Cloud Consultant at AWS, walks through building an event-driven architecture for a fictional company, Plant Based Pizza, sharing the mistakes he made on real systems along the way. His central point: events are a business language, and their schema is the contract everything else depends on.

He says up front that this is not a talk about AWS services, just boxes and lines. It is one of the clearest introductions to event-driven design you will find, with enough intermediate patterns to keep experienced engineers awake.

## Why move off HTTP at all?

Plant Based Pizza already runs microservices, with an order processing service that has to know where the kitchen, pickup, delivery and new loyalty point services live. Each new service means changing the order service, and a failure in loyalty points, nowhere near the critical path, can stop the business taking orders.

He frames this through types of coupling (technology, location, temporal, data format, data type, semantic) and Gregor Hohpe's rule: "The appropriate level of coupling depends on the level of control you have over the endpoints." Tight coupling among three services your team owns is fine. Across team or company boundaries, reduce it. Event-driven architecture, in Martin Fowler's framing, reverses the dependencies: the order service no longer knows who listens.

## Business events, not button clicks

An event is an immutable fact, like a light switched on (no un-switching it, only a new light switched off event). But a Windows Forms button click or an S3 object created notification is a technical event. Event-driven systems run on business events: order confirmed, pizza boxed, staff member clocked in. Two pizza companies would have different events because they speak different languages, and that is the point.

That makes events first-class citizens with event-first design. "Your event schema is your API in event driven systems," James Eastham said at Conf42 Cloud Native 2024.

## Sparse or fat events?

His first implementation published a sparse notification event, order confirmed with just an ID, and had the kitchen call back for details. He has done this for real: it works until there are five, then ten subscribers all hammering the producer, at which point the order service catches fire. Producers should be unaware of their consumers.

Event-carried state transfer, a fat event with the order inside, removes the callback but couples everyone to the schema. His multi-currency story shows the cost: change the order value from a number to a value-and-currency object for the kitchen, and you discover an analytics service depending on the old shape. In his words, "you've just broken a system that you didn't even know existed."

His answer is a mix of process and structure:

- **Governance without bureaucracy**: breaking changes go through a lightweight, asynchronous RFC.
- **The metadata/data pattern**, or the CloudEvents specification, giving each event a type, source, unique ID (so consumers can be idempotent), time and, crucially, a version.
- **Parallel versions**: publish v1 and v2 side by side, ask consumers to move, then switch off v1.

Where does he land on fat versus sparse? It depends, and he admits he keeps changing his mind. One option he is exploring is events carrying a wider set of identifiers, order ID plus customer ID and delivery address ID, so each service still owns its data but knows what to look up.

## Subscribers own their load

With HTTP, callers worry about the callee's rate limits and auth. With pub/sub, that responsibility moves to the subscriber. A queue at the subscriber's boundary absorbs a sudden 100x burst and acts like an anti-corruption layer where incoming schemas can be validated.

## Async all the way, except at the edges

Asynchrony brings eventual consistency, explained with paying for pizza in cash (strongly consistent) versus by card (the charge shows up eventually). You cannot solve it, only architect for it. Observability needs a trace ID and span ID (OpenTelemetry) or at least a correlation ID in every event to reconstruct cause and effect.

At the boundary, thin synchronous APIs accept commands, validate, store and publish. Events drive the business logic, and queries read views the order service keeps updated from the same events, so the furious refresh of the order status page returns fast. His final advice: start small, and if you have an HTTP estate, simply begin publishing events alongside it.

## Who should watch

Developers starting their first event-driven service, and teams whose event bus has quietly become a distributed monolith. Bring a pizza.

## Related Conf42 talks

- Md Mostafa Al Mahmud on [orchestrating event-driven architectures](https://www.conf42.com/Cloud_Native_2024_Md_Mostafa_Al_Mahmud_eventdriven_architectures_orchestrating) at the same event.
- Grace Jansen on [living in an event-driven world](https://www.conf42.com/Enterprise_Software_2021_Grace_Jansen_event_driven_world) at Conf42 Enterprise Software 2021.
- Henrik Rexed on [event-driven observability with OpenTelemetry](https://www.conf42.com/Observability_2023_Henrik_Rexed_event_driven_observability_opentelemetry).

[Watch James Eastham's talk](https://www.conf42.com/Cloud_Native_2024_James_Eastham_event_driven_system)

[Watch the talk on YouTube](https://youtu.be/rD-Q-U_X5EA).

## Watch the talk

[So You Want To Build An Event Driven System?](https://www.conf42.com/Cloud_Native_2024_James_Eastham_event_driven_system) at Conf42 Cloud Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

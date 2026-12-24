# Choreograph between bounded contexts, orchestrate inside them

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/cloud2024/choreography-between-contexts-orchestration-within

In short: Md. Mostafa Al Mahmud (Brain Station 23) at Conf42 Cloud Native 2024 on mixing EventBridge choreography and Step Functions orchestration in EDA

The choreography-versus-orchestration debate has a tidy answer, and Md. Mostafa Al Mahmud, Software Engineer at Brain Station 23 and an AWS Community Builder in the serverless category, gives it at Conf42 Cloud Native 2024: use events on a bus between bounded contexts, and a workflow engine inside a context where order, state and retries matter. On AWS that means Amazon EventBridge for the first and AWS Step Functions for the second.

It is a broad introduction to event-driven architecture (EDA) on AWS, from the vocabulary up to a Step Functions error-handling demo, with a best-practices list that borrows heavily from domain-driven design.

## The building blocks, and the one property that matters

He starts with the vocabulary: events are immutable records that something happened (an order created, a payment received); producers publish them; consumers react, possibly many per event; brokers sit in between, either as routers that push to subscribers or as stores that consumers pull from. The payoff is loose coupling: in his e-commerce example, orders, billing, shipping and inventory chained by synchronous calls fail together, while services that only know event formats can change independently.

The property he singles out is idempotency, because EDA retries by design. A Lambda triggered by an order-placed event fails on a network blip, the service retries, and without a guard you have a duplicate order. The fix is an idempotency key inside each event so a consumer can tell it has already processed it.

## Five patterns, mapped to services

- **Point-to-point**: a queue as a mailbox, one consumer. Amazon SQS or Amazon MQ.
- **Publish-subscribe**: one message, many subscribers. SNS topics for simple fan-out, EventBridge buses for routing on message attributes.
- **Event streaming**: consumers pull and track their own position. Kinesis Data Streams or Amazon MSK.
- **Choreography**: no central controller; each service reacts on its own.
- **Orchestration**: a coordinator controls order and state. Step Functions or Amazon MWAA.

"While choreography promotes decentralized and flexibility, orchestration provides centralized control and coordination," Md. Mostafa Al Mahmud said at Conf42 Cloud Native 2024. The useful part is where he puts the line. Between bounded contexts, say sales and support, or an order service and an inventory service, choreography over EventBridge keeps each side ignorant of the other's internals. Inside one context, such as insurance-claim document processing, where an orchestrator classifies an upload as a driver's licence or a car photo, routes it to the right extractor and writes the result, orchestration gives you order, state and error handling. A producer can do both at once: emit events on the bus for others while running its own Step Functions workflow internally.

## A KYC workflow as the worked example

The example to remember is know-your-customer onboarding. An account system publishes a new-account-request event; a Step Functions workflow in a dedicated KYC service runs identity verification and a risk assessment; depending on the outcome it publishes account-approved or account-rejected; EventBridge rules route those to the account domain and the customer service domain. Loose coupling between domains, a readable sequence inside one, little custom code.

On Step Functions he covers the standard-versus-express choice: standard workflows run up to a year with exactly-once execution, priced per state transition, suited to long-running, auditable processes; express workflows run up to five minutes with at-least-once execution, priced by number and duration, suited to high-rate streaming and IoT ingestion. The demo then shows Retry and Catch states sending a custom Lambda error and a timeout to fallback steps.

## Best practices worth stealing

The closing list is a good checklist: event storming workshops to find the business events with every stakeholder in the room; notification events versus event-carried state transfer (thin pings versus rich payloads); the conformist pattern, an anti-corruption layer and an open host service for contracts between contexts; revisiting event design regularly; and deciding which events need ordering. "Not all events need to arrive in the specific sequence," he notes, but when an order-updated event must follow order-created, use a service that guarantees it: Kinesis preserves order within a shard, SQS FIFO within a message group ID.

## Who should watch

Developers new to EDA on AWS who want the service map and the DDD vocabulary in one sitting. Experienced event-driven folks will find the choreography-plus-orchestration framing and the KYC example the parts worth their time.

## Related Conf42 talks

- James Eastham (AWS) on [whether you really want to build an event-driven system](https://www.conf42.com/Cloud_Native_2024_James_Eastham_event_driven_system), from the same event.
- Dmitry Khorev (Mero) with [an introduction to the saga pattern for distributed transactions](https://www.conf42.com/Cloud_Native_2023_Dmitry_Khorev_saga_pattern_distributed_transactions).
- Urmila Raju (AWS) on [observability for modern event-driven applications](https://www.conf42.com/Observability_2024_Urmila_Raju_modern_event_applications).

[Watch Md. Mostafa Al Mahmud's talk](https://www.conf42.com/Cloud_Native_2024_Md_Mostafa_Al_Mahmud_eventdriven_architectures_orchestrating)

[Watch the talk on YouTube](https://youtu.be/PXiE6AE30nM).

## Watch the talk

[Event-Driven Architectures: Orchestrating Cloud Native Workflows](https://www.conf42.com/Cloud_Native_2024_Md_Mostafa_Al_Mahmud_eventdriven_architectures_orchestrating) at Conf42 Cloud Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

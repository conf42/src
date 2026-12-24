# Your microservices lost the database rollback, sagas buy it back

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/cloud2023/saga-pattern-choreography-vs-orchestration

In short: Dmitry Khorev (Mero) at Conf42 Cloud Native 2023 on the saga pattern, compensating transactions, and choosing choreography or orchestration

Split a monolith into microservices and the first thing you lose is the free rollback your database gave you. At Conf42 Cloud Native 2023, Dmitry Khorev, Senior Software Engineer at Mero, gives a compact introduction to the saga pattern: a sequence of local transactions, each publishing an event that triggers the next, with compensating transactions to undo the work when a step fails. He runs one stock-trading example through choreography and orchestration so the trade-offs are concrete rather than abstract.

It is an intro talk, and says so in the title. If you already run sagas in production, this is a refresher; if you are about to split your first service off the monolith, it is a good 20 minutes.

## What breaks when the transaction crosses services?

Khorev starts with ACID and a monolith. A trading app has an order service that coordinates a fiat currency service (does the buyer have the money?), a stock service (does the seller have the shares?) and an audit service that writes one audit record per operation. In the monolith that is four writes in a single database transaction. A race condition leaves a buyer short of funds? Throw an exception, the database rolls back, nothing moved.

Now give each service its own database. The happy path still looks fine, but his failure case is the one every team eventually ships: the order service cannot reach the currency service, the stock service goes ahead anyway, the audit service logs the stock movement, and the shares changed hands while no money did. As he puts it, transactions within a single service are usually ACID, "but cross service data consistency requires a cross service transaction management strategy."

## Sagas trade rollback for compensation

A saga is that strategy. Each service commits its own local transaction and publishes a message or event. When a step fails, the saga runs compensating transactions that counteract the earlier steps. In his example the stock service rejects the transfer, the audit service marks the earlier logs as rejected, the currency service writes a reverse transfer between the two accounts, and the order service learns the trade was fully rolled back. Nothing is deleted; new records cancel the old ones, which is also what your auditors want.

## Choreography: no boss, many listeners

In choreography, services exchange events over a shared message broker with no central controller. His event names make it readable: the order service emits `ORDER_CREATE`, the currency and stock services listen and emit `CURRENCY_TRANSFERED` and `STOCKS_TRANSFERED`, the audit service listens to everything and finally emits `ORDER_COMPLETE`. On failure the stock service emits `ORDER_CANCEL`, and everyone who already did work runs their compensation.

Pros: good for simple workflows with few participants, no extra service to run, no single point of failure. Cons: the workflow gets confusing as steps are added, participants consuming each other's events can form cyclic dependencies, and integration testing needs every service running. His events map for just four services already takes some effort to document, which is the honest warning.

## Orchestration: one service that knows the plan

In orchestration a central orchestrator tells each participant which local transaction to run, tracks the state of each task and drives recovery. In his error path the transfers succeed but the audit check fails, so the orchestrator sends `ORDER_CANCEL` to everyone who already acted, waits for confirmations, and only then tells the order service the trade is cancelled.

Pros: suits complex workflows and participants added over time, no cyclic dependencies because the orchestrator depends on the participants and not the other way round, and participants do not need to know about each other. Cons: more design work for the coordination logic, and the orchestrator is a new point of failure.

## What to get right before production

His closing checklist is short and correct. Sagas require a new way of thinking about consistency, they are hard to debug, and the complexity grows with the number of participants. Handle transient failures and make steps idempotent so retries do not double-transfer money. And add observability to track the saga workflow from day one, not after the first mystery imbalance.

## Who should watch

Backend engineers about to split a service that touches money, stock or anything else that must add up, and anyone who needs a clear diagram to explain sagas to their team.

## Related Conf42 talks

- Alparslan Avci on [distributed transactions in a service mesh](https://www.conf42.com/Cloud_Native_2022_Alparslan_Avci_distributed_transactions_service_mesh).
- James Eastham on [building an event-driven system](https://www.conf42.com/Cloud_Native_2024_James_Eastham_event_driven_system).
- Bogdan Sucaciu on [event-driven architectures with Apache Kafka](https://www.conf42.com/Enterprise_Software_2021_Bogdan_Sucaciu_event_driven_architectures_apache_kafka).

[Watch Dmitry Khorev's talk](https://www.conf42.com/Cloud_Native_2023_Dmitry_Khorev_saga_pattern_distributed_transactions)

[Watch the talk on YouTube](https://youtu.be/v7LMAKTNXik).

## Watch the talk

[An Introduction to Saga Pattern for Distributed Transactions](https://www.conf42.com/Cloud_Native_2023_Dmitry_Khorev_saga_pattern_distributed_transactions) at Conf42 Cloud Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

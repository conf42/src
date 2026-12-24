# The best fix for money-moving race conditions is no concurrency at all

Conf42 Blog, 2026-12-11. https://www.conf42.com/blog/platform2024/actor-model-kafka-kills-lost-updates

In short: Nikita Melnikov (Atlantic Money) at Conf42 Platform Engineering 2024 on replacing row locks and distributed locks with Kafka-backed actors in Go

A transfer that is cancelled by compliance and marked as paid in the same second is not an edge case in fintech; it is a Tuesday. At Conf42 Platform Engineering 2024, Nikita Melnikov, VP of Engineering at Atlantic Money (and formerly of Tinkoff Bank and Tinkoff Investments, where he worked on systems handling 300,000 requests per second), walks through why database locks and distributed locks struggle with this, and how his team models each transfer as an actor fed by Kafka instead.

The thesis is in the abstract: "the best concurrency is no concurrency." Rather than coordinating many writers, make sure each transfer only ever has one.

## Where does the lost update come from?

The example is Atlantic Money's own flow. A customer sends $100 to have €90 delivered. Between "wait for dollars" and "send euros" sit a stack of steps: record payment details, screen sanction lists, run anti-fraud, check limits, calculate fees, exchange currencies.

Meanwhile, the compliance service decides to cancel the transfer. Two transactions both select the transfer with status `CREATED`, one sets `CANCELLED`, the other sets `PAYMENT_RECEIVED`, both commit. Read the row afterwards and the status is whichever write landed last. For a payments company, undefined status is not an acceptable answer.

## Why not just SELECT FOR UPDATE?

It works, and it is simple: no new tools, no new abstractions, Postgres blocks the second transaction until the first commits. The problem is arithmetic. With an average processing time of five seconds and 100 operations a second, you have 500 active transactions, most of them idle while calling external services or writing audit data.

That costs resources and, worse, eats connection pools. With a pool of 16 connections and concurrent work on the same transfer, each request grabs a connection and waits on the lock until the pool is empty and nothing else, including unrelated customers, can be served.

## And locks?

A Go `sync.Mutex` per transfer works until you run more than one node. Then a pay request on node 1 and a cancel request on node 2 each hold their own perfectly valid lock, which is to say no lock at all.

Distributed locks via Hazelcast, ZooKeeper, etcd, Consul or Redis fix that and bring a new list of problems: ordering (nodes in different zones reach the lock manager at different speeds, so who gets the lock is hard to reason about), acquisition timeouts, holding timeouts, what to do when you lose the lock mid-process or crash holding it with partial state, and deadlocks when you need locks on the transfer, the customer and the recipient in different orders. Melnikov is candid that he knows no way to guarantee freedom from deadlocks other than testing, "but testing is super complex in distributed systems," he said at Conf42 Platform Engineering 2024.

## Treat the transfer as a state machine

The pivot is modelling. A transfer is a finite state machine: `created`, `payment_received`, `checks_sent`, `checks_pending`, then approved or rejected. State transitions happen only through commands (`ReceivePayment`, `SendChecksForProcessing`, `ApplyCheckResult`), each state allows only certain commands, and a command can trigger effects such as sending the next command. You cannot jump from payment received back to waiting for payment because the domain does not allow it.

That gives three requirements: communication through messages, durable message storage, and one-at-a-time handling per transfer.

## How Kafka and actors deliver that

Kafka covers the first two. Using the transfer ID as the message key routes every command for a transfer to the same partition, and `acks=all` buys durability at the cost of latency. Consumer groups cover the third: each partition is consumed by exactly one instance, so each transfer is processed sequentially, while consumers still scale horizontally.

On top sits the actor model, explicitly as a concept rather than a full Erlang or Akka implementation (no supervision trees, no location transparency). The Go interfaces are small: a `Storage` to get and put state by key, an `Actor` with `Receive(state, command)`, a mailbox and a command producer. The Kafka consumer loads state, calls the actor and saves the new state.

Two production details stop it from being a toy:

- **The double-write problem.** Write to Postgres and then crash before producing to Kafka, and you are inconsistent. The fix is the outbox pattern: save new state and outgoing effects in one Postgres transaction, then let Debezium stream the outbox table into topics like `compliance.commands`, `payments.commands` and `transfer.events`.
- **Toxic messages.** A bad format, wrong version, logic error or unexpected state should not block a partition forever. Those go to a dead-letter topic.

## Who should watch

Backend engineers building anything with money, inventory or bookings, where two writers on one record is a correctness bug, and Go developers curious about actors without adopting a framework. The first half is a clear tour of why the usual fixes break; the Kafka and actor design is the payoff.

## Related Conf42 talks

- Lorna Mitchell on [going big with Apache Kafka](https://www.conf42.com/Golang_2021_Lorna_Mitchell_go_big_apache_kafka_open_source) at Conf42 Golang 2021.
- Bogdan Sucaciu on [demystifying event-driven architectures with Apache Kafka](https://www.conf42.com/Enterprise_Software_2021_Bogdan_Sucaciu_event_driven_architectures_apache_kafka).
- Alexandr Kolobov on [high-load systems in social network development](https://www.conf42.com/Platform_Engineering_2024_Alexandr_Kolobov_highload_systems_development), the same event.

[Watch Nikita Melnikov's talk](https://www.conf42.com/Platform_Engineering_2024_Nikita_Melnikov_concurrency_actor_financial)

[Watch the talk on YouTube](https://youtu.be/F7P_NuoFYsk).

## Watch the talk

[Effortless Concurrency: Leveraging the Actor Model in Financial Transaction Systems](https://www.conf42.com/Platform_Engineering_2024_Nikita_Melnikov_concurrency_actor_financial) at Conf42 Platform Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

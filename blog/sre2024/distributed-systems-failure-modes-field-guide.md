# A field guide to the ways distributed systems lie to you

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/sre2024/distributed-systems-failure-modes-field-guide

In short: Aleksei Popov (Stenn Technologies) at Conf42 SRE 2024 on distributed systems failure modes and a fix for each, from idempotency keys to fencing tokens

Networks drop requests, clocks drift, garbage collectors freeze the world, and followers serve yesterday's data. Aleksei Popov, Software Engineering Manager at Stenn Technologies, used his Conf42 SRE 2024 talk to catalogue those failure modes one by one and pair each with a concrete pattern, then zoomed out to cybernetics, service types and SRE principles for keeping a growing microservice estate under control.

It is a dense, wide survey, closer to a guided tour of *Designing Data-Intensive Applications* than a war story, and useful precisely because it puts so many patterns side by side.

## Why go distributed at all?

Popov starts with the case for leaving the monolith: you can't scale modules independently, complexity is harder to contain, every change means redeploying everything, one huge codebase lacks enforced rules, and you're locked into one runtime. Microservices buy horizontal scalability, high availability, geographic distribution, technology choice and easier architecture control. The price is a list of troubles: unreliable networks, unreliable clocks, process pauses, eventual consistency, observability and evolvability.

## What do you do when the network loses your request?

A request can be lost, queued, hit a crashed or paused node, or be processed while the response is lost or delayed. You can't tell which. His sequence of fixes:

- **Timeouts** on the caller side, which is often fine for back-office tools.
- **Retries**, since most network issues are temporary.
- **Idempotency keys**, because a retry of a request the server already processed can create duplicate orders or payments. The server checks the key and returns the previous response.
- **Circuit breakers**, to fail fast instead of hammering a service that is already struggling and triggering cascading failures.

## How do you stop concurrent writes eating each other?

"Concurrency is one of the most intricate challenges in distributed systems," Popov said at Conf42 SRE 2024. Two operations updating the same account balance without protection means the last write wins and money goes missing. In ACID databases the practical answer is snapshot isolation, built on MVCC, which most popular SQL databases offer and which detects lost writes. Many NoSQL stores trade ACID for BASE, so he shows compare-and-set, using Cassandra's lightweight transactions with `IF NOT EXISTS` and `IF` conditions. For exclusive access to a resource there's the lease, which expires automatically if its holder dies.

## The dual write problem

Write to the database, then publish to Kafka, and one of the two can fail. Publish first and commit second, and other systems react to a transaction that never happened, which, as he dryly notes, leads to interesting conversations with the legal team. The fix is the transactional outbox: write events to an outbox table in the same transaction and let a relay poll and publish them, giving at-least-once delivery (consumers must be idempotent anyway). The alternative is log tailing, reading changes from the database's transaction log with connectors: less application code, more coupling to the database.

## Clocks, leaders and pauses

"Unreliable clocks is one of the most tricky problems in distributed systems," he said. Time-of-day clocks drift with NTP; monotonic clocks are fine for durations but can't be compared across machines. Precision Time Protocol exists for regulated or real-time cases, at significant cost.

When a leader dies, followers need consensus to elect a new one. He walks through Raft: heartbeats, elections, log replication, and commits once half the followers acknowledge. Read-after-write surprises from eventual consistency get the simple fix of reading from the leader for the user who just wrote. Matters like sanctions checks can't tolerate the lag at all.

Process pauses (GC stop-the-world, VM suspension, context switches, I/O delays) break leases: a paused client wakes up still believing it holds a lease that has already gone to someone else. Fencing fixes it with a monotonically increasing token that the data store checks, rejecting writes with a stale one.

## Keeping it evolvable

Observability gets distributed tracing with Jaeger, plus a preference for orchestration over choreography for visibility (with the orchestrator made highly available, since it is otherwise a single point of failure). Then cybernetics: systems thinking, feedback loops, adaptability, goal-oriented design via domain-driven design, and hierarchy. He argues the fallacy is that all microservices are the same, and proposes service types: public apps and APIs, backend-for-frontend, product workflows, reusable domain components such as KYC or payments, gateways and adapters, and platform components, grouped behind macro-domain APIs at scale.

The SRE section covers embracing risk, SLAs/SLOs/SLIs, automating toil, monitoring everything and simplifying, plus infrastructure as code and Jepsen-style fault injection. He closes with Gall's Law and three ways to measure complexity: cyclomatic complexity, time to train a new engineer, and explanation time.

## Who should watch

Backend engineers moving from a monolith to services, and SREs who want a vocabulary for the failure modes their developers keep rediscovering. Each pattern gets a slide's worth of time, so treat it as a map and go deeper on the ones that bite you.

## Related Conf42 talks

- Dmitrii Pakhomov on [Scala strategies for fault-tolerant fintech](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Dmitrii_Pakhomov_resilience_fintech_strategies), from the same event.
- Prathamesh Sonpatki on [policies and contracts in distributed systems](https://www.conf42.com/Site_Reliability_Engineering_2023_Prathamesh_Sonpatki_policies_contracts_distributed_systems).
- Dmytro Hlotenko on [distributed systems resilience](https://www.conf42.com/Cloud_Native_2026_Dmytro_Hlotenko_distributed_systems_resilience).

[Watch Aleksei Popov's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Aleksei_Popov_maze_complexity_distributed_systems)

[Watch the talk on YouTube](https://youtu.be/hm9Yt_dQ5jo).

## Watch the talk

[Mastering the Maze: Practical Strategies for Navigating Complexity in Distributed Systems](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Aleksei_Popov_maze_complexity_distributed_systems) at Conf42 Site Reliability Engineering (SRE) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

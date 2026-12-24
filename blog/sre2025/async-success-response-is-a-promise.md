# An async success response is a promise your queue has to keep

Conf42 Blog, 2026-12-01. https://www.conf42.com/blog/sre2025/async-success-response-is-a-promise

In short: Vignesh Kuppa Amarnath of MSRCOSMOS at Conf42 SRE 2025 on zero data loss in async messaging via replication, acknowledgement protocols and recovery.

The user saw "success". The broker then fell over, and the event never got processed. Vignesh Kuppa Amarnath, a software engineer at MSRCOSMOS who works with clients in tax, health insurance and payroll, opened his talk at [Conf42 Site Reliability Engineering 2025](https://www.conf42.com/sre2025) with exactly that failure, and spent the rest of it on the patterns that close the gap: message replication with acknowledgements from every destination, durable persistence, structured recovery, and consistency levels chosen per business need.

It is a compact, conceptual talk. Expect definitions and design steps rather than broker configuration, which makes it a good primer before you go read your Kafka or RabbitMQ durability settings with fresh suspicion.

## Asynchronous means you answered before you knew

The opening example is the whole thesis. A web service accepts an event, drops it on a queue and returns success. In a synchronous system the user would learn about a failure in real time; in the async design the response goes out without any guarantee that the event was fully processed. If the messaging system goes down at the wrong moment, you have told someone something that is no longer true.

Kuppa Amarnath lists the distributed-system problems that make this worse: message tracking blind spots where the flow of messages becomes hard or impossible to follow, inadequate recovery mechanisms, and inconsistent state across nodes that should agree. For SREs the consequences are unpredictable recovery times, data integrity issues, and the dreaded post-failure reconciliation.

## Replicate, acknowledge, persist, verify

The prevention side is a four-step replication architecture: distribute the message across multiple nodes, get acknowledgements from all destinations, keep the replicas synchronised, and ensure durability during failures. The distributed acknowledgement protocol repeats the shape in more detail: send to every node involved, require a confirmation receipt from each, persist on multiple nodes for a durable period, and verify that distribution actually completed.

None of this is exotic. The value of the talk is in stating it as a checklist that you can hold a system against, especially one where an acknowledgement quietly means the message reached one broker's memory and nothing more.

## Three ways back after the crash

For recovery he describes three techniques. Snapshot-based recovery restores from consistent point-in-time backups, avoiding complex message reconstruction. Replay-based recovery rebuilds state systematically from transaction logs so nothing is lost during recovery. Peer-assisted recovery lets healthy nodes collaboratively rebuild a failed peer, spreading the recovery workload and cutting downtime.

He adds standardised message formats such as JSON or XML with schema enforcement, so that validation and transformation stay simple when messages cross team boundaries.

## Pick consistency like you pick a budget

The performance section is where the trade-offs live. Eventual consistency buys throughput and less synchronisation overhead at the cost of temporary staleness. Strategic caching lowers response times and backend load if invalidation is done carefully. Partitioning balances load, isolates failure domains and scales horizontally.

A chart walks the spectrum from strong consistency through quorum and read-your-writes to eventual consistency, with latency and throughput moving in opposite directions as you relax guarantees. The case study, described in outline, follows a team that lost data during a regional outage, redesigned around multi-region replication with quorum writes, and added end-to-end message tracking.

His closing advice fits on a sticky note: put data integrity ahead of raw performance, match the consistency level to the business need, start with the critical data path, and monitor everything. Without that last one, zero data loss is just a claim nobody can check.

## Who should watch

Engineers designing event-driven systems in domains where a lost message is a lost payment or a lost claim, and SREs who want a vocabulary for interrogating a messaging design. If you already run quorum writes with end-to-end message tracing, this is a review rather than new material.

## Related Conf42 talks

- [Choosing the right messaging platform for your event-driven application](https://www.conf42.com/DevOps_2024_Julien_Jakubowski_right_messaging_platform_rabbitmq), Julien Jakubowski (StreamNative), Conf42 DevOps 2024
- [NATS: the cloud-native challenger to Kafka](https://www.conf42.com/Kube_Native_2024_Mohamed_Moussaoui_nats_cloudnative_kafka), Mohamed Moussaoui (Amadeus), Conf42 Kube Native 2024
- [Migration from an on-prem messaging system to the cloud](https://www.conf42.com/Site_Reliability_Engineering_SRE_2026_Ran_Tao_migration_prem_messaging), Ran Tao (AWS), Conf42 SRE 2026

[Watch Vignesh Kuppa Amarnath's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Vignesh_Kuppa_Amarnath_zero_data_loss)

[Watch the talk on YouTube](https://youtu.be/p-S1aIJIW4w).

## Watch the talk

[Zero Data Loss at Scale: Building Resilient Asynchronous Messaging Systems for Modern Distributed Architectures](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Vignesh_Kuppa_Amarnath_zero_data_loss) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

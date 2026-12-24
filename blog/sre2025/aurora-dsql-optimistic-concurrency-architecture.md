# Inside Aurora DSQL, where latency is paid only at commit

Conf42 Blog, 2026-12-02. https://www.conf42.com/blog/sre2025/aurora-dsql-optimistic-concurrency-architecture

In short: Samuel Baruffi of AWS at Conf42 SRE 2025 explains Aurora DSQL internals, from Firecracker query processors to adjudicators, journals and witness regions.

A multi-region, active-active relational database usually means paying cross-region latency on every statement. Amazon Aurora DSQL pays it once, at commit. At Conf42 SRE 2025, Samuel Baruffi, Principal Global Solutions Architect at AWS, took the service apart component by component to show how optimistic concurrency, synchronised clocks and a replicated journal make that possible.

This is an AWS architect explaining an AWS product, announced at re:Invent in December 2024 and in public preview when he recorded. It's also a genuinely good distributed-systems lesson, because he spends most of the time on how it works rather than why to buy it.

## What problem it's aimed at

Samuel starts with the limits of a traditional Postgres box: one server caps capacity, a single instance hurts availability, read replicas help but are fiddly, and patching and tuning cost engineering time. DSQL is serverless and Postgres-compatible, scales reads, writes, compute and storage independently, and has no servers to patch.

## Single region or linked regions

A single-region cluster runs active across three availability zones, with compute, transaction logs and storage replicated independently, for 99.99% availability. A multi-region cluster offers 99.999%: two linked regions, each with its own endpoint, as equal peers with no leader. Reads stay local; writes replicate synchronously at commit, so RPO is zero. A third witness region holds only a copy of the journal so there is always a quorum, and has no endpoint.

## Follow a pizza order through the system

The components are a front end, query processors, adjudicators, a journal, a crossbar and storage. Samuel's example is a user ordering pizza in Virginia.

A read (select restaurants with rating 4) goes from the front end to a query processor, which takes a start time from the Amazon Time Sync Service, using GPS and atomic clock references so regions agree on time. It looks up the shard map and reads straight from storage. No adjudicator, no journal.

A read-write transaction (pick a restaurant, pick an item, insert the order) takes a snapshot at its start time. Every read and write then happens inside the query processor, which buffers writes in a private workspace and lets you read your own writes. Nothing touches storage, and nothing crosses regions, until commit. Then cross-region latency applies once: tens of milliseconds for nearby regions, a hundred or more for distant ones.

## Query processors are Firecracker microVMs

The query processor runs Postgres inside a Firecracker microVM, the same open-source technology built for Lambda in 2018, on bare metal hosts. Each transaction gets its own, so the fleet scales from zero to very large numbers as load demands. Isolation is snapshot isolation.

## The adjudicator decides who wins

At commit, the query processor sends the adjudicator its write set and start time, essentially asking it to pick a commit time if nobody else has written those keys since. If two transactions modified the same row, the first to commit wins and the second is aborted, and the application must retry. Transactions touching different rows, say item 93 and item 97, both commit. The result is no deadlocks, but your code needs retry logic, which is the practical takeaway for anyone building on it.

Durability lives in the journal, not storage. A transaction counts as committed once the journal acknowledges it; the crossbar uses the journal's ordering to apply updates to storage in sequence, even across several journals.

## When a region goes down

If one linked region fails, adjudicator leadership for its keys moves to the healthy region, the journal remains durable across the surviving region and the witness, and the healthy endpoint keeps serving reads and writes. You move traffic yourself, by switching endpoints or with Route 53 health-checked routing. You can place the witness between distant regions to optimise latency.

## Who should watch

Anyone evaluating distributed SQL, and engineers who like to know what happens between BEGIN and COMMIT. The adjudicator section alone is worth it.

## Related Conf42 talks

- [Alexey Ozeritskiy on optimising a distributed SQL database engine](https://www.conf42.com/DevOps_2024_Alexey_Ozeritskiy_distributed_sql_database_optimization).
- [Dmitry Khorev's introduction to the saga pattern for distributed transactions](https://www.conf42.com/Cloud_Native_2023_Dmitry_Khorev_saga_pattern_distributed_transactions), the application-side alternative.
- [Trista Pan on building a distributed PostgreSQL ecosystem](https://www.conf42.com/Cloud_Native_2022_Trista_Pan_postgresql_distributed_secure_database_ecosystem).

[Watch Samuel Baruffi's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Samuel_Baruffi_amazon_aurora_dsql) from [Conf42 SRE 2025](https://www.conf42.com/sre2025).

[Watch the talk on YouTube](https://youtu.be/E0RpuwHBifU).

## Watch the talk

[Amazon Aurora DSQL: The Future of Scalable, Distributed Relational Databases](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Samuel_Baruffi_amazon_aurora_dsql) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

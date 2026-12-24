# Queuing theory explains why your autoscaler won't fix latency

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/platform2023/queuing-theory-for-microservice-calls

In short: Oresztesz Margaritisz (EPAM) at Conf42 Platform Engineering 2023 on latency, availability maths, queuing theory and back pressure between microservices

Autoscaling buys you throughput, not latency, and most teams find out the hard way. At Conf42 Platform Engineering 2023, Oresztesz Margaritisz, Chief Software Engineer at EPAM, works through the forces behind every service-to-service call (latency, availability, reliability, queuing theory and Conway's law), then shows four production fixes, ending with a noisy client tamed by per-API-key RabbitMQ queues.

The first half is the physics. The second half is war stories, with numbers.

## What can't you negotiate with?

**Latency.** Light needs about 27 ms to cross the US and back in theory, more like 41 ms in fibre, and 50 to 60 ms between AWS regions in practice. Under load, cross-region replication can stretch to 500 to 600 ms. Every synchronous multi-region write pays it. Research on page load time shows more bandwidth stops helping early, while lower round-trip time keeps helping. That is why scaling out won't fix latency.

**Availability.** Four components at 99% each give a single machine 96%. A client-server-database chain of 99% parts drops to 88.5%. He built a microservices availability simulator to check such numbers.

**Reliability.** A write can fail on the way in, during processing, or on the way back, and in that last case the client can't know whether to retry. That is why two-phase commit struggled at scale and why at-least-once delivery beats exactly-once in practice. A page that needs 100 requests, each 99% reliable, succeeds well under half the time.

## Why think in marbles?

His queuing model uses orange marbles in and green marbles out. With 100 ms per item, one worker does 10/s and eight items take 800 ms. Two parallel workers give 20/s and 400 ms. Split the work into two 50 ms stages and you also get 20/s, but latency stays at 800 ms. Oresztesz said at Conf42 Platform Engineering 2023: "So interestingly, latency did not change, but throughput increased." That, he argues, is the quiet trick of reactive libraries. Separate queues also give each producer its own quality of service, so one greedy client can't starve the rest. And when arrival rate beats departure rate for long enough, you will fail unless you add back pressure or rate limiting.

On Conway's law: service ownership need not mean schema ownership. Move it to whichever side changes more, and use contract tests, schema registries or schema federation as the number of teams on each side grows.

## What did it look like in production?

- **Rapid read protection** (from Cassandra): the coordinator fires a backup request when a replica is slow. With 99% per node, the query lands near 99.99%, and p99 improves.
- **CQRS for a read-heavy, almost immutable workload**: writes go through Amazon SQS to DynamoDB, which smooths bursts and keeps write capacity low. Reads hit Hazelcast replicated across read nodes, so new nodes warm up from their peers and a cache miss gets pushed proactively to the others.
- **A client library from hell**: a shared library downloaded and unzipped a config archive from S3 at startup, slowing every dev environment and failing health checks during deploys. It had no off switch but a configurable URL, so they shifted left with a containerised mock S3 sidecar holding an empty archive and a real one.
- **Region pinning**: a cookie marks a user's home region, and only users whose shopping cart lives in the other region pay the roughly 60 ms cross-region read. An auction system used the same idea, writing bids to the Kafka cluster where the auction started and mirroring them out with MirrorMaker.

## How do you tame a client that sends 15,000 requests at once?

The finale. One client fetched its recent keys, then fired about 15,000 value lookups at once. DynamoDB autoscaling lagged and throttled. A statistics write in the same path forced write capacity to match read capacity.

Step one moved the stats write to its own thread, which leaked memory through Java's effectively unbounded queue (it is sized to the maximum integer) until the orchestrator killed the pods. Step two used Resilience4j: a bulkhead capped at 25 queued items inside a circuit breaker, after which write capacity could finally drop. Retries gave no fairness. Per-instance rate limiting broke as autoscaling added instances. Istio's Redis-backed rate limiting changed the API to HTTP 429s, so they skipped it.

Back to queuing theory. The default client timeout was 30 seconds ("for every library it looks like timeout is 30 seconds"), so 15,000 items means 500 operations a second: 4 ms per item with two workers, a realistic 10 ms with five. The fix was RabbitMQ request-reply queues per API key, with overflow settings and per-queue prefetch, and workers that nack when DynamoDB throttles. In his sandbox rebuild, five workers finished the burst in 30 seconds, as designed, and one run even hit 500 ops/s.

## Who should watch

Backend and platform engineers who own service-to-service traffic, or whoever is about to answer a latency problem with more pods. His slides list plenty of references, and the sandbox is on his GitHub.

## Related Conf42 talks

- Wisdom Matthew on [distributed caching and queueing in the cloud](https://www.conf42.com/Cloud_Native_2025_Wisdom_Matthew_distributed_caching_queueing) at Conf42 Cloud Native 2025.
- Rohit Ghumare on [sidecar-less service mesh](https://www.conf42.com/Platform_Engineering_2023_Rohit_Ghumare_sidecarless_service_mesh__is_it_a_dream_or_a_reality_) at the same event.
- Rehana Sultana Khan on [AI-driven rate limiting for APIs](https://www.conf42.com/JavaScript_2025_Rehana_Sultana_Khan_rate_limiting_cost) at Conf42 JavaScript 2025.

[Watch Oresztesz Margaritisz's talk](https://www.conf42.com/Platform_Engineering_2023_Oresztesz_Margaritisz_aspects_of_microservice_interactions)

[Watch the talk on YouTube](https://youtu.be/Y3exQA1iY7k).

## Watch the talk

[Aspects of Microservice Interactions](https://www.conf42.com/Platform_Engineering_2023_Oresztesz_Margaritisz_aspects_of_microservice_interactions) at Conf42 Platform Engineering 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

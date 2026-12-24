# Most microservice slowness starts in the database layer

Conf42 Blog, 2026-12-01. https://www.conf42.com/blog/sre2025/performance-engineering-starts-at-the-database

In short: Sudhakar Reddy Narra of ServiceNow at Conf42 SRE 2025 on query tuning, concurrency, layered caching, smart load balancing and chaos tests for fast, resilient services.

One composite index took a query from around two seconds to under 50 milliseconds. That is the kind of detail Sudhakar Reddy Narra, a senior staff performance engineer at ServiceNow with 17 years in the field, brings to [Conf42 SRE 2025](https://www.conf42.com/sre2025). His talk lays out a layered framework for fast, resilient cloud microservices, and most of it is built from fixes he shipped in production: query rewrites, connection pools, caches, routing and chaos experiments.

It is a long, dense talk, and one of the more concrete performance sessions you'll find. Each section ends with a number and a reason.

## A pyramid, with the database at the bottom

Narra frames the work as a pyramid. The foundation is architecture, code and infrastructure: clear service boundaries (an order service talking to billing through events instead of direct API calls), no N+1 queries, idempotent APIs that survive retries, Kubernetes autoscaling, Terraform and read replicas. On top of that sit engineering practices: performance tests in CI/CD, automated observability, SLOs enforced through the lifecycle. Then measurable results, and finally business value.

The results he reports: average response times cut from over 400 ms to under 100 ms through query tuning and caching, roughly three times the throughput at peak, a 75 percent cut in storage for a key table, and concurrent users scaled from about 1,000 to 5,000 on the same infrastructure. On one project, he says, cloud cost fell by about 40 percent while handling five times more users.

## Fix the queries before buying hardware

In his experience, 60 to 70 percent of performance bottlenecks live in the database layer, so he starts there. The classic N+1 pattern (one API call fanning out into N+1 queries) got collapsed into a single query. Slow and frequent queries were found with database logs, New Relic and Oracle AWR reports, then fixed with missing indexes, fewer joins and query hints. APIs were tuned to fetch what the UI shows: if a page lists ten records, don't fetch a hundred. Selective denormalisation of a reporting table removed three joins and made dashboard queries much faster. Oracle got optimizer hints and SQL plan baselines; MySQL got EXPLAIN-driven tuning. Query optimisation, he notes, isn't glamorous, but it is one of the highest-ROI efforts in performance engineering.

## Concurrency is a resilience feature

The concurrency section treats throughput and stability as the same problem. Default connection pool settings were replaced with dynamic pools, split for read-heavy and write-heavy services, which he says cut connection overhead by about 40 percent in the busiest services. An order service that blocked on inventory calls was rewritten as event-driven, using RxJava or Spring WebFlux. Custom thread pools and backpressure let the system shed load gracefully instead of failing in cascade. Cascading timeouts from the database up to HTTP clients, plus circuit breakers, kept a dead dependency from exhausting thread pools. Timeouts, in his words, are brakes.

## Cache every layer, invalidate carefully

Caching runs from client to database: cache-control headers, ETags and versioned static assets on the client; edge caching at the API gateway for slow-changing endpoints like product listings, with targeted invalidation; cache-aside with in-memory and Redis caches in the app, with TTLs set by how volatile each dataset is; and cached results for expensive reports, kept consistent with write-through. Load balancing got smarter too: requests classified by priority (a profile lookup outranks a monthly report), routing driven by health and capacity, weighted and geo-aware distribution, and graceful degradation with cached fallbacks.

## Test performance and failure on purpose

Observability ties it together: RED metrics for services, USE for infrastructure, structured logs with correlation IDs, OpenTelemetry or Jaeger tracing (which showed most checkout latency came from a downstream payment system), and SLO-driven alerting. Performance testing runs at four levels, from unit benchmarks in pull requests to production-like JMeter and Gatling runs that pause deployment when an SLO is missed. One end-to-end test found a two-second checkout delay caused by a synchronous email call.

Chaos engineering closes the loop: testable hypotheses about critical flows, a scoped blast radius, progressive rollout from dev to canary in production, auto-termination thresholds, and every finding turned into a fix. One experiment exposed a slow downstream API stalling the homepage; a timeout plus cached fallback cut failover from minutes to seconds.

## Who should watch

Backend and performance engineers, SREs who own latency SLOs, and anyone about to throw more pods at a problem that might be one missing index. Expect breadth over depth on any single technique, and no code on screen.

## Related Conf42 talks

- [Architectural Caching Patterns for Kubernetes](https://www.conf42.com/Cloud_Native_2021_Rafal_Leszko_architectural_caching_patterns_kubernetes), Rafal Leszko (Hazelcast), Conf42 Cloud Native 2021
- [Distributed Caching & Queueing in the Cloud](https://www.conf42.com/Cloud_Native_2025_Wisdom_Matthew_distributed_caching_queueing), Wisdom Matthew (NALA), Conf42 Cloud Native 2025
- [Leveraging AI-Powered Predictive Analytics to Optimize Enterprise Database Performance](https://www.conf42.com/Machine_Learning_2025_Solomon_Chigurupati_analytics_database_performance), Solomon Chigurupati, Conf42 Machine Learning 2025

[Watch Sudhakar Reddy Narra's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Sudhakar_Reddy_Narra_beyond_optimization_engineering)

[Watch the talk on YouTube](https://youtu.be/8AonvzPWEng).

## Watch the talk

[Beyond Optimization: Engineering Resilient Cloud Microservices with SRE Principles at Scale](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Sudhakar_Reddy_Narra_beyond_optimization_engineering) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

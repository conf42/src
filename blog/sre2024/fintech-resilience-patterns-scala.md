# Six resilience patterns a fintech team uses to sleep at night

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/sre2024/fintech-resilience-patterns-scala

In short: Dmitrii Pakhomov (Tinkoff) at Conf42 SRE 2024 on bulkheads, in-memory caches, reloadable config, fallbacks, retries and circuit breakers in Scala

One slow backend can exhaust a shared connection pool and take every feature down with it. Dmitrii Pakhomov, Architect and Scala Tech Lead at Tinkoff, opened his Conf42 SRE 2024 talk with that scenario, then worked through the six patterns his team relies on for high-load systems that move user money: bulkhead, in-memory cache, reloadable config, fallback, retry and circuit breaker.

"Resilience patterns are practices that help software survive when things go wrong," Pakhomov said at Conf42 SRE 2024. None of the patterns is new; the value is in his recipes for when each pays off and where it bites back.

## Why does one slow backend break everything?

His example app calls three backends through HTTP clients that share one connection pool, plus CPU and RAM. If backend one turns slow, its requests sit waiting and fill the pool, so calls to healthy backends two and three can't go out. One failure becomes a total outage.

The bulkhead, named after a ship's watertight compartments, gives each HTTP client its own limit on concurrent requests, so only features tied to the slow backend degrade. The same idea isolates any resource: cap background jobs, or cap incoming requests so a traffic surge (say, from an upstream service losing its caches) gets errors instead of crashing your app with out-of-memory. In Scala he builds it from two semaphores, one limiting concurrency and one forming a queue of pending requests to absorb short spikes.

## Can a cache make you more reliable than your backends?

Yes, he argues, and the reasoning is neat. If an operation needs several backends and each fails independently, your error rate is higher than any one of theirs. An in-memory cache takes the network out of the path: "Caches stored in memory have zero chance of error." Fewer network calls and lower latency come along for free, and your app can end up with a lower error rate than its dependencies.

That is easy for non-personalised data like news feeds. For per-user data, you need requests from a user to land on the same instance, and he says you don't need a heavy sticky-session system for it: a stable load-balancing algorithm such as consistent hashing on user ID is enough, and when a node fails only that node's users get rebalanced.

For data every request needs, like access policies or subscription plans, even a cached source is a critical dependency. If it's small, replicate it fully: load a snapshot at startup and stream updates from a topic. Every read then comes from memory.

## What about the twelve-factor fast-startup rule?

Replicating data at startup breaks the twelve-factor disposability principle of fast startup. Pakhomov's view is that fast startup mostly exists so platforms can move workloads, and Kubernetes already copes with slow starters via startup probes. The real cost is slow rolling updates when you need to change a timeout or cache TTL in a hurry.

His fix is reloadable config: keep configuration in a concurrent variable refreshed by a background thread, so changes apply without restarts. The hard part is that HTTP or database clients may need reinitialising for new timeouts to apply, though some, like the Cassandra Java driver, already reload their configuration on the fly. As a bonus, the same mechanism gives you feature flags.

## Fallbacks, retries and the circuit breaker

A fallback serves a lower-quality backup instead of an error, often a fallback cache holding the last successful response. A stale balance with a delayed-update note beats a big red error box, and it buys the owning team time to fix the backend.

Retries cut error rates too, and they're simpler than caches because there is no cache invalidation, one of the famously hard problems. But retrying against a failing backend multiplies its traffic and makes things worse, so retries must come with a circuit breaker: when the error rate passes a threshold, block calls for a while, then let a few through to test recovery.

His last point is the most opinionated. Retries and circuit breakers often live in load balancers, but infrastructure lacks error context: it can't always tell whether an error is retryable, or whether it should count towards the breaker's threshold. So sometimes they belong inside the application. And don't skip telemetry, since good logs and metrics make all of this tunable.

## Who should watch

Backend engineers on high-availability services, Scala or not, who want a practical refresher on resilience patterns with trade-offs attached. It's short and focused, and pairs well with a longer distributed systems talk.

## Related Conf42 talks

- Aleksei Popov on [practical strategies for complexity in distributed systems](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Aleksei_Popov_maze_complexity_distributed_systems), from the same event.
- Tanveer Gill on [graceful degradation when everything goes wrong](https://www.conf42.com/Chaos_Engineering_2023_Tanveer_Gill_graceful_degradation_everything_goes_wrong).
- Praful Konduru on [resilience, scalability and fault tolerance](https://www.conf42.com/Cloud_Native_2025_Praful_Konduru_resilience_scalability_faulttolerance).

[Watch Dmitrii Pakhomov's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Dmitrii_Pakhomov_resilience_fintech_strategies)

[Watch the talk on YouTube](https://youtu.be/00erK_Js9Yg).

## Watch the talk

[Resilience in Fintech: Scala-Powered Strategies for Building Fault-Tolerant Systems](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Dmitrii_Pakhomov_resilience_fintech_strategies) at Conf42 Site Reliability Engineering (SRE) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

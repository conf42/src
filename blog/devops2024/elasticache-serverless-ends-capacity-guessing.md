# ElastiCache Serverless ends the cache capacity guessing game

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/devops2024/elasticache-serverless-ends-capacity-guessing

In short: Indika Wimalasuriya (Virtusa) at Conf42 DevOps 2024 on AWS ElastiCache Serverless replacing cache capacity planning, plus the traps of easy caching

Every cache cluster you have ever sized was either too big (you paid for it) or too small (your users paid for it). At Conf42 DevOps 2024, Indika Wimalasuriya, Associate Director of Managed Services at Virtusa, walked through [AWS ElastiCache Serverless](https://www.conf42.com/DevOps_2024_Indika_Wimalasuriya_aws_elastic_cache_serverless), announced at re:Invent 2023, as the way out of that trade-off, and then spent his closing minutes on the new mistakes a one-minute cache makes easy.

It's an overview for engineers deciding whether to try it, not a benchmark or a migration story.

## Why does a few milliseconds matter?

He opens with the familiar argument that speed is revenue, backed by the usual industry figures: Walmart saw conversions rise 2% for every second shaved off page load, COOK gained 7% by cutting load time by 0.85 seconds, and Mobify measured a 1.11% conversion lift per 100 ms on its homepage. Caching frequently accessed, rarely changing data is the decades-old answer, buying low latency, high throughput and a layer you can scale separately from the database.

## Which AWS cache, then?

AWS had three in-memory options before serverless, and his comparison is useful on its own:

- **ElastiCache for Memcached**: simple, non-persistent, no replicas or automatic failover.
- **ElastiCache for Redis**: adds persistence, replication, backups, failover, sharding and Global Datastore.
- **MemoryDB for Redis**: durable, and the only one of the three tuned for ultra-low sub-millisecond latency.

## What actually hurts with server-based caches?

His list: capacity management, scaling (on which metric?), operational load (patching, backups, security), manual high availability, the cost of a separate high-spec cluster, and slower development because every feature now has a cache design to think about. If he had to pick one, it's capacity, because capacity is cost.

Anyone who has done a capacity plan and shipped it to production lands in one of two groups. Over-provision and you bleed money on headroom you never touch. Under-provision and every traffic spike above the line becomes a customer-facing incident. That is the gap he expects serverless caching to close.

## What does serverless change?

The numbers he gives for ElastiCache Serverless:

- A cache created in under a minute, with no capacity to manage.
- 700 microseconds at p50 and 1.3 milliseconds at p99.
- Up to 5 TB of storage.
- A 99.99% availability SLA and a single endpoint.
- PCI-DSS and SOC compliance, HIPAA eligibility.

Pricing comes in two parts: data stored in GB-hours (each cache is metered for at least 1 GB), and ElastiCache Processing Units (ECPUs), where each read or write consumes 1 ECPU per kilobyte transferred and extra vCPU time or data scales it up. He quotes about $0.125 per GB-hour in US East at the time, and reminds you it varies by region.

The setup is three clicks: choose serverless, name it, create. Connect with `openssl s_client` to the endpoint, `set` a key, `get` it back. He skips a live demo because, honestly, there isn't much to watch.

## The new trap: caching because you can

This is the best part of the talk. When standing up Memcached or Redis took real effort, teams asked whether they needed a cache at all. "But here, now that we can make a cache within less than 1 minute, I would say someone would just go and create a cache and rely on that," Indika Wimalasuriya said at Conf42 DevOps 2024. His anti-patterns:

- **Over-reliance on caching**: critical data must still be retrievable from the primary source, with fallbacks in place.
- **Ignoring cache misses**: handle them gracefully and detect them quickly.
- **Neglecting security**: AWS runs the infrastructure, but the data in the cache is yours to authenticate, authorise and encrypt.

And the best practices to pair them with: pick an access pattern (read-through, write-through, write-behind, cache-aside, refresh-ahead), use efficient serialisation such as MessagePack, Protocol Buffers or Avro, design cache keys like `user_profile:{user_id}`, and monitor hit and miss rates, latency, evictions, transfer volume and size.

## Who should watch

Teams on AWS running ElastiCache clusters sized by guesswork, or about to add a cache to a service for the first time. If you want load tests or a cost comparison against a provisioned cluster, the talk doesn't have them; it's a capability tour with a sensible checklist at the end.

## Related Conf42 talks

- Rafal Leszko on [architectural caching patterns for Kubernetes](https://www.conf42.com/Cloud_Native_2021_Rafal_Leszko_architectural_caching_patterns_kubernetes) at Conf42 Cloud Native 2021.
- Shailin Saraiya on [caching for millions at low latency](https://www.conf42.com/Platform_Engineering_2025_Shailin_Saraiya_cache_millions_latency) at Conf42 Platform Engineering 2025.
- Abhishek Gupta on [Go and Redis](https://www.conf42.com/Golang_2023_Abhishek_Gupta_go_redis_better_together) at Conf42 Golang 2023.

[Watch the talk on YouTube](https://youtu.be/4PBB6X_f3X8).

## Watch the talk

[Maximizing Speed, Costs and UX with AWS ElastiCache Serverless](https://www.conf42.com/DevOps_2024_Indika_Wimalasuriya_aws_elastic_cache_serverless) at Conf42 DevOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

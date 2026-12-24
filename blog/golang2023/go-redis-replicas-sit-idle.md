# Go and Redis, and why your read replicas are probably idle

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/golang2023/go-redis-replicas-sit-idle

In short: Abhishek Gupta (AWS) at Conf42 Golang 2023 on using Redis from Go with go-redis, from data structures and pipelines to cluster gotchas

You added read replicas to your Redis cluster, and with default client settings every read still goes to the primary. At Conf42 Golang 2023, Abhishek Gupta, Principal Developer Advocate at AWS, gives a practical tour of Redis from Go: which client to pick, how the core data structures map to go-redis calls, two demos (a worker queue and a WebSocket chat), and the production gotchas that trip up newcomers, the idle replicas included.

## Why do Go and Redis fit together?

His answer is simplicity. Redis is a key-value store whose values are the data structures developers already use daily: strings, hashes, lists, sets, sorted sets, plus streams, geospatial indexes and HyperLogLog. Go keeps its tooling and language small. He also stresses that "contrary to popular opinion, redis is not just a cache." It is a solid messaging platform, can be made highly available with replication or cluster mode, and can persist to disk.

Some context from the talk: Redis was open-sourced in 2009 and has topped the DB-Engines charts since 2013. He cites the claim that 75% of CNCF projects are written in Go.

## Which Go client should you use?

- **go-redis**: the most popular, well documented, and now under the official Redis GitHub organisation. He uses it throughout.
- **Redigo**: stable and long-lived, but its API is too loosely typed for his taste, and the deal-breaker is no Redis Cluster support.
- **rueidis**: newer, supports RESP3 features like client-side caching, and builds commands with a builder pattern that keeps type safety. Its site has benchmarks against go-redis.

## What do the basics look like in go-redis?

Connect with `NewClient`, then issue a `Ping`, because creating the client does not open a connection and failing fast is good practice. Strings use `Set` and `Get`, with an optional TTL after which Redis deletes the key for you. `HSet` accepts key-value pairs, a slice, a map or a struct with `redis` tags, which is the natural way to store objects. Sets get `SAdd`, `SCard` for unique counts and `SIsMember`.

Two features he urges you to try yourself. **Pipelines** batch commands into one round trip; his demo inserts a million keys. "If you do not invoke the exec function, your pipeline will not get executed." **HyperLogLog** counts unique items in near-constant space: a million fake IP addresses took about 50 MB as a set and only a fraction of a megabyte with `PFAdd`.

## What do the demos show?

**Worker queue on lists.** A producer registers fake users and workers send welcome emails to a mock SMTP server, using a Go library that speaks the Celery protocol over a Redis list. Start a second worker and the jobs spread across both automatically. Inside `redis-cli` you can see the `celery` list (139 tasks at that moment) and base64-decode a JSON task payload.

**Chat with pub/sub and WebSocket.** Each gorilla/websocket connection is mapped to a username. Incoming messages are published to a Redis channel, and a broadcaster goroutine subscribed to that channel pushes each message to every connected user. Redis absorbs the fan-out that makes stateful WebSocket servers hard to scale.

## What goes wrong in production?

- **Wrong connection mode.** Standalone, cluster and Sentinel need different constructors (`NewClient`, `NewClusterClient`). go-redis v9 also offers a universal client. Some providers hide the mismatch behind a generic error.
- **Networking.** With Amazon ElastiCache, nodes live in a VPC, so Lambda, EKS or ECS clients need the right VPC and security group setup. Read your provider's docs.
- **Scaling.** Redis is in-memory and single-threaded, so more RAM helps and more cores barely do. Add replicas for read-heavy loads. Write-heavy loads need Redis Cluster with more shards, since each shard has one primary that takes writes.
- **Idle replicas.** Cluster clients route reads to primaries by default, so new replicas will "sit idle, believe it or not." In go-redis set `ReadOnly`, or `RouteByLatency` or `RouteRandomly`, which enable it too.
- **Hash slots.** Redis Cluster has 16,384 slots, and multi-key operations fail across slots. Hashtags like `{customer42}` force related keys into one slot.
- **Sharded pub/sub**, added in Redis 7, scales pub/sub in a cluster with the same hashtag trick. `ForEachShard` and `ForEachMaster` fan bulk operations out across goroutines.

## Who should watch?

Go developers starting with Redis, and teams that already run it and want a checklist for cluster mode. Seasoned Redis operators will know most of the gotchas, but the go-redis specifics are handy.

## Related Conf42 talks

- Ilia Sergunin on [transaction management and the repository pattern](https://www.conf42.com/Golang_2023_Ilia_Sergunin_transaction_management_repository_pattern) at the same event.
- Karthik Reddy Beereddy on [self-healing streaming with Redis Streams on Kubernetes](https://www.conf42.com/Kube_Native_2025_Karthik_Reddy_Beereddy_streaming_redis_selfhealing) at Conf42 Kube Native 2025.
- Brian Sam-Bodden on [extending Redis](https://www.conf42.com/Rustlang_2022_Brian_SamBodden_extending_redis) at Conf42 Rustlang 2022.

[Watch Abhishek Gupta's talk](https://www.conf42.com/Golang_2023_Abhishek_Gupta_go_redis_better_together)

[Watch the talk on YouTube](https://youtu.be/IfL6J_6el7E).

## Watch the talk

[Go and Redis, better together!](https://www.conf42.com/Golang_2023_Abhishek_Gupta_go_redis_better_together) at Conf42 Golang 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

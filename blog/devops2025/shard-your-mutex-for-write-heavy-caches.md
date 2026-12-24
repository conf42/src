# Shard the mutex when your cache is write-heavy

Conf42 Blog, 2026-12-07. https://www.conf42.com/blog/devops2025/shard-your-mutex-for-write-heavy-caches

In short: Aleksander Iskhakov, CTO of Tools for Brokers, at Conf42 DevOps 2025 benchmarks sharded locking against mutexes and shared mutexes in C++.

A reader-writer lock is a great fix for read-heavy code and does nothing for write-heavy code. Aleksander Iskhakov, CTO at Tools for Brokers, uses that gap to frame his Conf42 DevOps 2025 talk on sharded synchronization: split a shared container into a fixed number of independently locked shards, and threads stop queueing behind one mutex. He shows it in C++, benchmarks it, and then warns you not to reach for it too early.

## The example: a transactional cache

The running example is concrete. A `std::map` keyed by user ID, each value a vector of transactions, with three operations: read a user's transactions, write a new one, and pop the accumulated transactions for processing. Access it from a thread pool without synchronisation and you get data races, plus nastier bugs, like writing through an address that went stale when the tree rebalanced after a pop.

Step one is a plain mutex with `lock_guard`. Correct, but under load the threads spend more and more time waiting, and transactions get processed late.

## Shared mutexes help only when reads dominate

Step two is a reader-writer lock: `std::shared_mutex`, with `shared_lock` for reads and a unique lock for writes. If most operations just check transactions, readers run in parallel and the occasional writer waits briefly. Aleksander says it works like a charm in read-heavy settings.

Then he flips the workload. Remove reads entirely, keep only write and pop (a cache bombarded with transactions from many threads, drained now and then for processing), and both operations modify the container. The shared mutex is now pointless and you are back to one operation at a time.

## Partition by key, lock per partition

The insight comes from the data: every operation touches one user. One mutex per user would work, but you would need a synchronised container of caches, which puts you back where you started. Sharding is the middle ground. Pick a fixed number of shards, route each user ID by `user_id % N` (modulo instead of ID ranges, because newer users with higher IDs are likely more active), and give each shard its own mutex. The vector holding the shards needs no lock, because the shards never move: their addresses stay fixed no matter how many writes and pops happen.

## What the benchmark showed

His test ran on a machine with a concurrency of eight, with about 2,000 writes and 300 pops per second. Sharding nearly eliminated time spent waiting for the lock compared with a single mutex. More shards did not help much beyond four. His hypothesis, flagged as a hypothesis, is that the useful shard count is tied to hardware concurrency, so bigger servers may benefit from more. At 100,000 shards, effectively one mutex per user since IDs were generated in that range, he saw no speed gain and a much larger memory bill.

At a lower load (500 writes and under 100 pops per second) the advantage shrinks. Sharding only wins when a queue of waiting operations actually builds up. Absent that, the simple mutex is fine, and the extra code is a cost with no payoff.

## Who should watch

Backend and systems engineers working on multi-threaded services, especially in trading or payments where write bursts are normal. The C++ is light and the principles carry to any language. He published the cache implementations and benchmark code on GitHub and invites people to rerun the tests.

## Related Conf42 talks

- [Concurrency primitives of Golang - how to use and how not to](https://www.conf42.com/Golang_2021_Piyush_Verma_concurrency_primitives) by Piyush Verma covers the same trade-offs with Go's tools.
- [Effortless Concurrency: Leveraging the Actor Model in Financial Transaction Systems](https://www.conf42.com/Platform_Engineering_2024_Nikita_Melnikov_concurrency_actor_financial) by Nikita Melnikov avoids shared locks altogether.
- [Kube-Native Sharding: Multi-Zone Service Architecture for 99.99% Uptime](https://www.conf42.com/Kube_Native_2025_Rahul_Singh_Thakur_sharding_uptime_architecture) by Rahul Singh Thakur applies sharding at the service level.

[Watch Aleksander Iskhakov's talk](https://www.conf42.com/DevOps_2025_Aleksander_Iskhakov_sharded_synchronization)

[Watch the talk on YouTube](https://youtu.be/oAI6VCUxy_A).

## Watch the talk

[Unlocking Efficiency: Sharded Synchronization in High-Frequency Write-Heavy Systems](https://www.conf42.com/DevOps_2025_Aleksander_Iskhakov_sharded_synchronization) at Conf42 DevOps 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

# VK couldn't rewrite millions of lines of PHP, so it compiled them to C++

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/platform2024/vk-compiled-its-way-out-of-php

In short: Alexandr Kolobov (V Kontakte LLC) at Conf42 Platform Engineering 2024 on how VK scaled with custom storage engines, KPHP and heavy caching

When your PHP codebase is too slow and too big to rewrite, you can stop treating the language as fixed and compile it instead. At Conf42 Platform Engineering 2024, Alexandr Kolobov, a team lead at VK (V Kontakte), walks through how one of the world's largest social networks outgrew off-the-shelf tools: around 800 custom storage engine clusters, a PHP-to-C++ compiler called KPHP, caching everywhere, and a microservice that resizes images on the fly.

The lesson he draws is less about VK's specific stack than about the order of operations: find the biggest bottleneck, fix that, repeat.

## When is a system actually high-load?

Kolobov gives the checklist (millions of daily requests and concurrent users, terabytes to petabytes of data, three nines or better, geographic distribution) and then a one-line definition that is more useful than the list. "High Load is it when usual methods for processing requests, storing data, and managing infrastructure are no longer enough, and there is a need to create custom solutions," Alexandr Kolobov said at Conf42 Platform Engineering 2024.

His rough thresholds: over 10,000 requests per second, latency around 300 ms, availability above 99.99% and resource utilisation above 50%. VK, by the figures he shows, sits well past them: 100 million monthly users, 100 million posts and 9 billion post views a day, about 20,000 servers, 3 million requests per second at 120 ms latency and 99.94% availability.

## Why off-the-shelf tools stop fitting

His case against external solutions at this scale is specific. They are built for broad market applicability, which costs performance. They are well tested, but when you find a bug you cannot fix it quickly unless you are a committer, and upgrading to the fixed version can break compatibility. They need constant tuning and may not scale the way you need. Meanwhile user expectations have moved: maintenance windows used to be acceptable, five nines now means roughly five minutes of downtime a year, and growth can be explosive enough that scaling has to be linear at any moment.

## 800 tiny databases, each with one job

VK's first big break with convention came in 2009, when relational databases could no longer keep up. The team started writing its own storage engines: microservices with embedded databases written in C and C++, each built around one data structure and one kind of query. Messages, recommendations, photos, hints, lists, logs and news each get their own. By his count there are now about 800 engine clusters, and a task that needs an unusual structure or query gets a new engine.

The engines store data in simple, low-level structures, sometimes close to bare indexes, so reads need minimal processing. Master-slave replication and strict data-level sharding give horizontal scaling. Everything is cached heavily, often pre-computed, with sharded caches behind custom wrappers. At VK's size, he notes, caching stops being a performance trick and becomes the main way to keep load off the backend.

## The compiler that saved a rewrite

The code was the next bottleneck. Millions of lines of PHP were too slow, and rewriting them in another language was out of the question. VK's answer was KPHP, which translates PHP into C++. He reports it as about 10 times faster in production, and 2 to 40 times faster in synthetic tests. It now supports PHP 7 and 8 features and adds strict typing, shared memory, parallelism, coroutines, inlining and NUMA support. Alongside it the team built NoVerify, a PHP linter for large codebases that checks git diffs before push, indexing about a million lines of code per second and analysing about 100,000.

Only after the storage and the code were fixed did VK move parts of the application to microservices in Go and Java over gRPC, mainly for time to market and the freedom to pick a language per service.

## Images: stop storing every size

The last bottleneck was content. Every image had to exist in several sizes for retina and non-retina mobile, web and other interfaces, and the pre-resized copies ate storage. VK dropped them and built ImageProcessor, a microservice that generates sizes on the fly, and moved delivery from JPEG to WebP. The results he quotes: photos 40% smaller and delivery 15% faster, a 50 to 100 ms improvement.

He closes by pointing out that the big players converge on the same moves: Netflix with EVCache and its own storage, Yandex with ClickHouse, LinkedIn with Espresso and Kafka, Twitter with Manhattan. And with a caveat: "there are no fixed rules for creating high load applications. It's always an experimental process."

## Who should watch

Backend and platform engineers whose systems are starting to outgrow their database or their language runtime, and anyone curious how a PHP shop reached millions of requests per second without a rewrite. It is a tour of decisions rather than a code walkthrough.

## Related Conf42 talks

- Dmitrii Ivashchenko on [a scalable ecosystem for a high-loaded multiplayer game](https://www.conf42.com/Platform_Engineering_2023_Dmitrii_Ivashchenko_building_a_scalable_ecosystem_for_highloaded_multiplay) at Conf42 Platform Engineering 2023.
- Rafal Leszko on [architectural caching patterns for Kubernetes](https://www.conf42.com/Cloud_Native_2021_Rafal_Leszko_architectural_caching_patterns_kubernetes) at Conf42 Cloud Native 2021.
- Karthickram Vailraj on [database sharding and replication for fintech](https://www.conf42.com/Platform_Engineering_2025_Karthickram_Vailraj_sharding_replication_database) at Conf42 Platform Engineering 2025.

[Watch Alexandr Kolobov's talk](https://www.conf42.com/Platform_Engineering_2024_Alexandr_Kolobov_highload_systems_development)

[Watch the talk on YouTube](https://youtu.be/JM-S7-ZAmeE).

## Watch the talk

[High-Load Systems: Overcoming Challenges in Social Network Development](https://www.conf42.com/Platform_Engineering_2024_Alexandr_Kolobov_highload_systems_development) at Conf42 Platform Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

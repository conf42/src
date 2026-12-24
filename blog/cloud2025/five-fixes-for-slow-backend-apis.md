# Five fixes for slow backend APIs, shown in Spring Boot

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/cloud2025/five-fixes-for-slow-backend-apis

In short: Garima Agarwal of Bank of America at Conf42 Cloud Native 2025 on pagination, async logging, caching, compression and connection pooling for faster APIs.

Slow APIs are rarely slow for exotic reasons. At Conf42 Cloud Native 2025, [Garima Agarwal](https://www.conf42.com/Cloud_Native_2025_Garima_Agarwal_backend_api_performance), Application Programmer at Bank of America, walked through five well-worn fixes (pagination, asynchronous logging, caching, payload compression and connection pooling) with a Spring Boot snippet for each.

It's a compact, practical checklist of a talk, about thirteen minutes, aimed at Java backend developers. If you've tuned a few APIs already, most of it will be familiar; if you're new to it, it's a good map.

## Name the bottlenecks first

Agarwal lists the usual suspects before the cures. Database queries, which are often the most time-consuming part of an API. Synchronous logging, where the request waits until each log line is written to disk. Large uncompressed payloads. Excessive database connections, where a surprising amount of time goes into opening and closing them. Redundant client requests from poor client-side logic or a double-tapped button. And no caching, so every request starts from scratch.

## Pagination: three flavours

For large datasets, fetching everything at once costs memory and latency. She compares offset-and-limit pagination, cursor-based pagination (a token marks the position, and the client sends it back for the next page) and page-number pagination with metadata like total pages. In Spring Boot, a controller can take a `Pageable` and return a `Page`, so only a slice of rows is fetched per request.

## Logging off the request path

Every synchronous log entry is a disk write the user waits for. Moving logging off the main thread with Logback's async appender (configured in `logback.xml`) or Log4j's equivalent keeps log lines in memory and flushes them in the background. It's the cheapest fix on the list, and probably the one most people forget is a fix at all.

## Cache what you read often

Spring's `@Cacheable` annotation intercepts a method call, returns the cached result if one exists for the same arguments, and otherwise runs the method and stores the result. Her point is the layer it creates between the application and the database: fewer database hits and faster responses for frequently accessed data.

## Compress, but check the CPU bill

Gzip is the widely supported default for text, while Brotli usually compresses better but more slowly. Agarwal adds the trade-offs people skip: compression costs CPU on both ends, small payloads may not be worth it, client and server have to agree on the algorithm, failures need error handling, and compression is not encryption. Spring Boot can turn on response compression with a few lines of configuration.

## Pool your database connections

Opening a fresh connection per request is pure overhead. A pool keeps connections open, lends one out, and takes it back. She recommends HikariCP and tuning the pool size to your traffic pattern, rather than picking a big number and hoping.

## The takeaways

She closes with the habits around the fixes: monitor and profile with Prometheus and Grafana, optimise queries, test and scale proactively for peak load, and put an API gateway with rate limiting in front of high-traffic services.

## Who should watch

Java and Spring Boot developers who own an API that got slower as it grew, and anyone preparing a performance checklist for code review. Engineers looking for distributed-systems depth (cache invalidation strategies, tail latency) will want to pair it with something heavier.

## Related Conf42 talks

- [What's next in the HTTP caching world](https://www.conf42.com/Cloud_Native_2023_Sylvain_Combraque_http_caching_world) by Sylvain Combraque at Conf42 Cloud Native 2023.
- [AI-Driven Rate Limiting for Scalable, Secure, and Cost-Efficient APIs](https://www.conf42.com/JavaScript_2025_Rehana_Sultana_Khan_rate_limiting_cost) by Rehana Sultana Khan at Conf42 JavaScript 2025.
- [Effective Observability in PostgreSQL, MySQL, and Other SQL Databases](https://www.conf42.com/DevOps_2024_Adam_Furmanek_observability_postgresql_mysql) by Adam Furmanek at Conf42 DevOps 2024, for when the slow part is the query.

[Watch Garima Agarwal's talk](https://www.conf42.com/Cloud_Native_2025_Garima_Agarwal_backend_api_performance) or the [YouTube recording](https://youtu.be/rR6IuqQIqJs).

## Watch the talk

[Optimizing Backend API Performance](https://www.conf42.com/Cloud_Native_2025_Garima_Agarwal_backend_api_performance) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

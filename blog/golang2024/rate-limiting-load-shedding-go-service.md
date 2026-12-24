# Autoscaling is too slow for a spike, so rate limit and shed load

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/golang2024/rate-limiting-load-shedding-go-service

In short: Ivan Lemeshev (Unity) at Conf42 Golang 2024 on surviving traffic spikes with five rate limiting algorithms and load shedding, built in Go

Autoscaling handles load that grows gradually. It does nothing for a burst that arrives faster than new instances can start, or for one client eating every core you have. At Conf42 Golang 2024, Ivan Lemeshev, Senior Software Engineer at Unity, overloads a small Go HTTP service on purpose, then walks through the two defences that work in that window: rate limiting and load shedding, with a Go implementation of each and the honest caveat that both cost something.

## What does overload actually look like?

A server can only run so many concurrent requests before it spends more time context switching and collecting garbage than doing work. Past that threshold latency climbs steeply, clients time out, and availability falls even though the process is technically still up. In the worst case it runs out of memory and dies.

His spike sources come in two kinds. The predictable ones are launches, sales, seasonal peaks and the daily rhythm of your audience. The unpredictable ones are viral posts, a competitor's outage sending users your way, DoS attacks, scraping bots, and slow external dependencies whose users retry their way into your service.

To make it concrete he builds a password-generator service in Go and runs it in a distroless container limited to one CPU and 300 MB of memory, with swap pinned to the same value so the container can't cheat. Grafana k6 ramps from 0 to 1,000 virtual users over two minutes, holds, then ramps to 2,000 and holds, each user sleeping 100 ms between requests (about ten requests per second each). At 1,000 users latency stays low. At 2,000 the container runs out of headroom and the latency percentiles shoot up.

## Which rate limiting algorithm should you pick?

He covers five, each with a trade-off:

- **Fixed window counter**: one counter per time window. Cheap and simple, but a burst straddling two windows can let through twice the limit.
- **Sliding window log**: stores a timestamp per request and counts those inside the window. Accurate, but memory grows with request volume.
- **Sliding window counter**: weights the previous window's count by how much the sliding window overlaps it. A middle ground: nearly as accurate, far cheaper.
- **Token bucket**: tokens refill at a steady rate, each request spends one. Low memory and smooth, but allows bursts up to the bucket size.
- **Leaky bucket**: requests drain at a fixed rate. Smoothest output, but a quick burst gets dropped even when the user is under their average rate.

His demo implements a token bucket keyed by client IP, behind a mutex, wrapped in middleware that answers 429 when `IsAllowed` says no, configured at a bucket size of one and a refill of one token per second. The k6 run shows lower average load and less extreme latency, but no miracle.

The reason matters more than the chart. Ivan Lemeshev said at Conf42 Golang 2024: "Using a rate limiter has its overhead and costs as well." An in-process limiter burns the same CPU it is trying to protect, and with several instances it needs shared state, such as counters in Redis, or a distributed limiter in an API gateway. His slides list Go packages to borrow rather than write: `golang.org/x/time/rate`, `uber-go/ratelimit`, `juju/ratelimit`, `mennanov/limiters`, `tollbooth` and others.

## Load shedding: fail some requests on purpose

Rate limiting is about fairness per client. Load shedding is about the server itself: when it detects that it is overloaded, it rejects random or non-critical requests, slows down background work, or redirects traffic, so the critical paths still answer in time. In his words, "A controlled slowdown is better than a complete system breakdown in this situation." The cost is explicit: some users get errors or delays, and some processing may be delayed or lost.

His detector is deliberately crude, and he says not to ship it: a ticker fires every 10 ms, and if the gap between ticks exceeds 11 ms the runtime is assumed to be starved, so an atomic flag flips and middleware returns errors until things recover. Under the same k6 profile it also lowered the average load. For the real thing he points to the Amazon Builders' Library article on using load shedding to avoid overload.

## Who should watch

Backend developers who have a vague sense that they should rate limit but have never compared the algorithms, and anyone who wants a reproducible overload test with Docker resource limits and k6. The Go code is small enough to read in the video; the production lessons are in the caveats.

## Related Conf42 talks

- Kirill Parasotchenko on [simple but common system design mistakes](https://www.conf42.com/Golang_2024_Kirill_Parasotchenko_system_design_mistakes) at the same event, rate limiters and retries included.
- Bryan Barkley and Vivek Deshpande on [Hodor, LinkedIn's overload protection](https://www.conf42.com/Site_Reliability_Engineering_2022_Bryan_Barkley_Vivek_Deshpande_hodor_overload_linkedin).
- Rehana Sultana Khan on [rate limiting](https://www.conf42.com/JavaScript_2025_Rehana_Sultana_Khan_rate_limiting_cost).

[Watch Ivan Lemeshev's talk](https://www.conf42.com/Golang_2024_Ivan_Lemeshev_resilient_traffic_spikes)

[Watch the talk on YouTube](https://youtu.be/H5a6psrN0GM).

## Watch the talk

[How to make your service more resilient in case of traffic spikes](https://www.conf42.com/Golang_2024_Ivan_Lemeshev_resilient_traffic_spikes) at Conf42 Golang 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

# Twenty-five years of HTTP caching RFCs, and the two that matter now

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/cloud2023/http-caching-rfcs-esi-cache-status

In short: Sylvain Combraque at Conf42 Cloud Native 2023 on HTTP caching from RFC 2616 to ESI, Cache-Status and targeted Cache-Control headers

Most teams treat Cache-Control as a header they copy from Stack Overflow and never read again. At Conf42 Cloud Native 2023, Sylvain Combraque, a freelance Go architect, creator of the Souin HTTP cache and maintainer of its Caddy cache module, walks through the history of HTTP caching standards, from HTTP/1.1 in 1999 to the two RFCs Mark Nottingham published in June 2022, with a live Edge Side Includes demo in the middle. The takeaway: the newest headers finally let each cache layer in your stack get its own instructions and tell you what it did.

He apologises up front for his accent ("I'm also a french baguette, so sorry for my baguette accent," Sylvain Combraque said at Conf42 Cloud Native 2023), then spends 30 minutes being very precise about headers.

## Why did HTTP/1.1 need to standardise caching at all?

Before 1999, HTTP/1.0 left most of the behaviour to providers, so each CDN and proxy did things its own way and supporting all of them was painful. RFC 2616 (HTTP/1.1, released the same month as The Matrix, he notes) defined the grammar of requests, responses and headers, and made the first attempt at standard caching. Its caching section opens with a line he clearly likes: "Caching would be useless if it didn't significantly improve performances."

He extends it for today: if your cache server is slower, more energy hungry or more expensive than your upstream, you may not need it either.

## The Cache-Control directives, request versus response

The most useful part for practitioners is the tour of directives and how they mean different things depending on context:

- `no-cache`, `no-store`, `max-age` and `no-transform` work on both sides. `no-transform` means the cache must not add or strip headers or gzip the body.
- Request-only: `max-stale` (accept a stale response up to x seconds stale), `min-fresh` (he admits he has no use case for it) and `only-if-cached`.
- Response-only: `public` versus `private` (shared caches versus the browser), `must-revalidate`, `proxy-revalidate` and `s-maxage` for shared caches.
- `cache-extension`, which lets a cache system define its own custom directives.

He also digs up the forgotten `Warning` header, which let a cache return a stale response with a warning attached. He only learned it existed by reading the RFC, and suspects most applications have never sent it.

## Edge Side Includes still earns its keep

ESI dates from 2001 and was never a ratified RFC, yet most CDNs and cache servers support it. The idea: cache a page as a template and fetch only the dynamic fragments. An article page is served from cache, the ESI processor finds an `esi:include` pointing at a dynamic user fragment, fetches it from upstream and splices it in. The browser never sees the tags. He covers `alt` fallbacks, `onerror="continue"`, `esi:try` / `attempt` / `except` blocks, comments, and variables pulled from cookies, host and path.

The demo runs Caddy as the proxy with his ESI module built from source, serving a page that exercises every tag. It fails once, he blames the demo effect, finds the wrong port, and it works on the retry, which is the most honest live demo genre there is.

## RFC 7234: Age and invalidation

The 2014 HTTP/1.1 caching RFC replaced the earlier rules with more detail. It added the `Age` response header (how many seconds the response has been stored) and spelled out invalidation: cache a `GET /books/1`, and a `PUT`, `POST` or `DELETE` on the same resource must invalidate it. He also covers `stale-while-revalidate`, which serves the stale copy while refreshing in the background, so clients still get data when the upstream is down.

## Cache-Status and targeted Cache-Control

The two 2022 RFCs are why the talk is worth watching now. Cache-Status gives each cache in the chain a standard way to report what it did: `hit`, `fwd` (forwarded, with a reason), `fwd-status`, `ttl`, `collapsed`, `key` and `detail` (for example, storage unreachable). He notes that the `Age` header plus the `ttl` should equal the storage duration.

Targeted Cache-Control solves layered caching. Picture client, CDN, Varnish, Caddy, upstream. The upstream sends `Cache-Control`, `CDN-Cache-Control`, a Varnish-specific and a Caddy-specific header, each with its own duration: Caddy keeps the response for an hour, Varnish for five minutes, the CDN for two minutes, and the browser stores it but must revalidate because of `no-cache`. A cache that does not recognise its targeted header falls back to plain `Cache-Control`.

## Who should watch

Backend and platform engineers running more than one cache layer, and anyone who has debugged a stale response by deleting things until it went away. It is a standards walkthrough with one demo, not a tuning guide.

## Related Conf42 talks

- Rafał Leszko on [architectural caching patterns for Kubernetes](https://www.conf42.com/Cloud_Native_2021_Rafal_Leszko_architectural_caching_patterns_kubernetes).
- Wisdom Matthew on [distributed caching and queueing](https://www.conf42.com/Cloud_Native_2025_Wisdom_Matthew_distributed_caching_queueing).
- Shailin Saraiya on [caching for millions of users at low latency](https://www.conf42.com/Platform_Engineering_2025_Shailin_Saraiya_cache_millions_latency).

[Watch Sylvain Combraque's talk](https://www.conf42.com/Cloud_Native_2023_Sylvain_Combraque_http_caching_world)

[Watch the talk on YouTube](https://youtu.be/ezF9ASaCfA8).

## Watch the talk

[What’s next in the HTTP caching world](https://www.conf42.com/Cloud_Native_2023_Sylvain_Combraque_http_caching_world) at Conf42 Cloud Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

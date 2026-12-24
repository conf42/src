# Two lines of memoization tripled a GraphQL subscription server

Conf42 Blog, 2026-12-09. https://www.conf42.com/blog/js2024/graphql-subscriptions-heap-memoize-lazy-proxy

In short: Gabriel Schulhof (Intel) at Conf42 JavaScript 2024 on cutting a Node.js GraphQL subscription server's heap with lazy proxies, memoization and heap diffs

A Node.js process that keeps hitting its heap limit is a detective story, and this one has a satisfying number of suspects. At Conf42 JavaScript 2024, Gabriel Schulhof, Software Engineer at Intel, told the story of the GraphQL subscription service at Auction.com: pods dying against a roughly 2 GB heap, a load test that pushed just 16 Kafka messages through in four minutes, and the sequence of fixes that took it past 6x the throughput with half the idle memory.

It is the best kind of performance talk: every change comes with a measurement, including the ones that didn't help.

## What was eating the heap?

The graph service answers about 85% of client requests. Subscriptions run over WebSockets and mostly rebroadcast Kafka messages: one pod consumes a message, publishes it through Redis with `graphql-redis-subscriptions`, and Redis forwards it to whichever pods have subscribers. The test rig on a laptop: a local Kafka broker, 4,000 WebSockets, and `kcat` loops flooding the broker with copies of one message. Baseline: 16 messages received and 56,000 sent in four minutes, or about 15 seconds per message fanned out to 4,000 clients.

The first culprit was the GraphQL context. Every connection's context carried wrappers for 32 backends with five HTTP methods each, so 160 objects per context times 4,000 contexts, while a typical response touches five or six. A JavaScript `Proxy` now builds each backend and method wrapper on first access. Memory dropped; throughput didn't, which told him the bottleneck was elsewhere.

## Why memoize a snake_case function?

Because node-clinic's flame graphs kept pointing at one function, `convertObjToSnakeKeys`, which deep-converts Kafka payloads into the snake_case field names the GraphQL schema uses. Replacing old lodash calls with native iteration gave a modest gain. The big one came from noticing that keys like `daysOnMarket` are a fixed vocabulary agreed by programmers, so there is no reason to convert the same key twice. Memoizing the conversion was "practically two lines", and messages received went from 16 to 69, a 3.3x jump.

Two more changes followed. The Babel build had been targeting the lowest common denominator browser for the server bundle too, with no spread, optional chaining or async/await; targeting Node.js 20 flattened the memory curve and nudged throughput to 3.7x. Then the converter stopped round-tripping through `Object.entries`, `Object.fromEntries` and `map`: plain loops, a new object only where keys change, and arrays modified in place. That took received messages to 6.3x the baseline.

## The 261,968 objects nobody needed

Chrome DevTools heap snapshots, diffed between idle and 4,000 connected sockets, showed 261,968 `Location` objects. GraphQL attaches a source location to every AST node of every parsed subscription, which only matters if you care where in the query string a token sat. Turning that off in the parser removed them.

The last round attacked the 50 data loaders and even more primers created for every context. Rewriting that big object literal by hand would have been ugly, so the team wrote a Babel plugin that replaces a fictitious `Proxy.lazy` call with a proxy that creates and memoizes each entry on first access. Add an LRU query cache keyed by the SHA-256 of the query string, holding the AST and a JIT-compiled function per query, and the idle plateau fell from 600 MB to 300 MB. Final count: 121 messages received and 484,000 sent, 6.6x and 7.6x the baseline.

## What actually fixed production?

With a straight face, he reports two things. A slow multi-day leak was handled by restarting every night: "nobody's watching their web sockets at like 2 AM," Gabriel Schulhof said at Conf42 JavaScript 2024, and clients reconnect within seconds. And the restarts finally stopped after moving to Yarn 4 and upgrading dependencies, which removed duplicate package versions and with them a package that wasted memory.

His takeaways: keep the GraphQL context lean, remember that execution speed and memory are not independent, and avoid `await` on values that aren't promises: "Don't use await because that creates like three promises every time you use await."

## Who should watch?

Anyone running GraphQL subscriptions or other long-lived WebSocket services on Node.js, and anyone who has never diffed two heap snapshots and should.

## Related Conf42 talks

- Muhammad Yasir Rafique on [diagnosing memory leaks in Node.js](https://www.conf42.com/JavaScript_2024_Muhammad_Yasir_Rafique_42_memoryleaks_nodejs_diagnostics) at Conf42 JavaScript 2024.
- Julian Jandl on [JavaScript heap memory leaks](https://www.conf42.com/JavaScript_2023_Julian_Jandl_js_heap_memory_leaks) at Conf42 JavaScript 2023.
- Mohammed Zubair Ahmed on [real-time chat performance for 100k users](https://www.conf42.com/JavaScript_2024_Mohammed_Zubair_Ahmed_41_realtimechat_performance_100kusers) at Conf42 JavaScript 2024.

[Watch Gabriel Schulhof's talk](https://www.conf42.com/JavaScript_2024_Gabriel_Schulhof_25_travails_memory_inmemory)

[Watch the talk on YouTube](https://youtu.be/96mm86QVmtg).

## Watch the talk

[In Memory Of Travails](https://www.conf42.com/JavaScript_2024_Gabriel_Schulhof_25_travails_memory_inmemory) at Conf42 JavaScript 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

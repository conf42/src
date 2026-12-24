# The Node.js memory leak was an event listener, as usual

Conf42 Blog, 2026-12-09. https://www.conf42.com/blog/js2024/node-memory-leak-event-listener-hunt

In short: Muhammad Yasir Rafique (Find My Facility) at Conf42 JavaScript 2024 on finding Node.js memory leaks with heap snapshots, --inspect and clinic.js

Servers restarting again and again under heavy traffic, and nobody sure whether to blame the server, a controller or a single function: that's the production story at the centre of Muhammad Yasir Rafique's talk at Conf42 JavaScript 2024. The Node.js Backend Developer at Find My Facility traces the leak back to the usual suspect, an event listener holding references to objects nobody needed, and lays out the toolkit that found it: heap snapshots in Chrome DevTools, Node's `--inspect` flag, clinic.js and `process.memoryUsage()`.

It's an introductory talk. If you've never opened a heap snapshot, it gives you the map; if you live in the Memory tab already, it will mostly confirm what you know.

## Why do leaks hurt more in Node.js?

Node's event-driven model keeps a lot of callbacks and functions in flight at once, which is why it shines for I/O-heavy work. It also means anything those callbacks forget to release piles up in one long-running process. The symptoms he lists are the ones to watch on your dashboards: memory usage that climbs over time, response times that get slower, and frequent garbage collection pauses. Left alone, it ends in crashes and restarts.

## How did the team find it?

At first, by flailing. He is candid that the team didn't know where to start, and the leak only showed up under heavy load. What worked was comparison over time. "With the help of the memory snapshots and profiling tools, our team was able to pinpoint the exact issue which causes the memory leaks," Muhammad Yasir Rafique said at Conf42 JavaScript 2024.

The method is simple and worth stealing: take a heap snapshot before a suspect operation and another after it, then look at what survived that should have been garbage collected. Run the process with `--inspect`, attach Chrome DevTools, and you get the same snapshot and heap comparison tooling you'd use in a browser, pointed at your server.

## The fix was boring, which is the point

The culprit was an event listener that kept references to unused objects alive after each run. The fix: remove listeners once their work is finished and clean up properly after every execution. Hard to spot, easy to repair, like most leaks.

He groups the common causes into three:

- **Accidental globals**, which live for the whole lifetime of the process (a beginner favourite).
- **Closures** that capture variables from an outer function and keep them around longer than intended.
- **Event listeners and callbacks** that are never removed, especially in long-running apps.

## Which tools for which stage?

His layering goes from manual to continuous:

- **Chrome DevTools and `--inspect`** for snapshot-by-snapshot investigation during development.
- **clinic.js** for broader diagnosis: memory leaks, but also CPU bottlenecks and slow queries.
- **`process.memoryUsage()`** logged from the app itself, tracking heap and RSS (resident set size) so growth shows up in your logs before it shows up as an outage.
- **New Relic or Datadog** for real-time memory monitoring in production, so you see the climb after a release instead of after the third restart.

He also gives the V8 garbage collector its due: it frees what's unreachable, and understanding what keeps an object reachable is most of the job.

## Who should watch

Backend developers who suspect a memory leak and don't yet have a routine for proving it. Real-time and high-concurrency systems get a short section at the end on why continuous operation makes leaks harder to catch.

## Related Conf42 talks

- Julian Jandl on [JavaScript heap memory leaks](https://www.conf42.com/JavaScript_2023_Julian_Jandl_js_heap_memory_leaks) at Conf42 JavaScript 2023.
- Gabriel Schulhof on [improving a graph service's performance, In Memory Of Travails](https://www.conf42.com/JavaScript_2024_Gabriel_Schulhof_25_travails_memory_inmemory) at Conf42 JavaScript 2024.
- Allon Mureinik on [preventing DoS attacks in Node.js](https://www.conf42.com/JavaScript_2024_Allon_Mureinik_4_dosattacks_nodejs_prevention) at Conf42 JavaScript 2024.

[Watch Muhammad Yasir Rafique's talk](https://www.conf42.com/JavaScript_2024_Muhammad_Yasir_Rafique_42_memoryleaks_nodejs_diagnostics)

[Watch the talk on YouTube](https://youtu.be/A1zbvng3KtM).

## Watch the talk

[Taming Memory Leaks in Node.js: A Deep Dive into Diagnostics and Solutions](https://www.conf42.com/JavaScript_2024_Muhammad_Yasir_Rafique_42_memoryleaks_nodejs_diagnostics) at Conf42 JavaScript 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

# Count heap objects, not bytes, when Go's GC hurts your p99

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/golang2023/go-gc-heap-objects-pinterest

In short: Nishant Roy (Pinterest) at Conf42 Golang 2023 on diagnosing Go garbage collection pressure and cutting heap objects with pprof and struct changes

If your Go service has a fine median and an ugly p99, the garbage collector is a prime suspect, and the number to watch is how many objects live on the heap, not how many bytes. At Conf42 Golang 2023, Nishant Roy, Engineering Manager for the ads serving platform at Pinterest, explains how Go's GC steals from your program under memory pressure, how to prove it is the culprit, and the changes that cut heap objects by around 20% without touching the logic.

Context for the stakes: his team's Go systems power an ad delivery business of over $2 billion a year.

## How does Go's GC end up slowing your program?

By default the collector runs whenever the heap has grown 100% since the last cycle. It uses a tricolour mark algorithm (white is collectible, black is in use, grey is undecided), which lets it run concurrently without the long stop-the-world pauses Java was famous for. It aims to use no more than 25% of available CPU.

The trouble starts when allocation outpaces cleanup. The GC then recruits your goroutines to help with marking, which keeps the heap in check and also slows your program down. Marking means scanning every object on the heap, so cost grows with the object count. Anything that escapes a function's scope, as decided by escape analysis, ends up there.

## How do you prove the GC is the problem?

Three steps. **Observe**: GC pressure shows up as high tail latency, typically p99, because collections are infrequent and only hit the last percent of requests. **Measure**: run with `GODEBUG=gctrace=1` to get a line per GC cycle with phase timings, CPU share and heap sizes before and after (he credits Ardan Labs' write-up for explaining the format). **Align**: line those cycles up against latency spikes. He ran a background goroutine that printed p90 and p99 latency at regular intervals next to the gctrace output and looked for correlation.

## Which tools show where the objects come from?

`runtime.MemStats` first. The three fields he watches are `HeapObjects` (his success metric for every optimisation), `HeapAlloc` (what triggers the next GC) and `HeapSys` (memory obtained from the OS, which is a blocking request if it keeps climbing). In his toy example a single `runtime.GC()` drops `HeapAlloc` from about 929 KB to 112 KB.

He also mentions the newer soft memory limit, which triggers GC at a heap size you choose instead of at 100% growth. Useful as a quick fix, but tuning actual heap usage gives more consistent wins.

Then pprof. Register the handler, run `go tool pprof -inuse_objects` (or `-alloc_objects`) against `/debug/pprof/heap`, and use `-http` to open the web UI. The graph view showed `bufio.NewReaderSize` responsible for about 45% of heap allocation in one example, and the flame graph makes the widest allocators obvious. In the CLI, `list` on a function gives allocations line by line.

## What actually reduces GC work?

Three levers: fewer objects on the heap, a lower allocation rate, and smaller data structures.

**Fewer long-lived objects.** Compute per-request data on demand instead of keeping it in a giant long-lived map. That costs more compute per request but trades unpredictable tail latency for predictable per-request work. Avoid nested pointers, because each referenced field becomes its own heap object. And watch strings: Nishant Roy said at Conf42 Golang 2023 that "Strings and binaries are treated as pointers under the hood."

That last point is his best example. A catalog map keyed by a string that encoded product ID and seller ID was switched to a struct key holding the two IDs. Total objects in the profile went from 132 million to 106 million, about 26 million fewer and roughly 20% of the heap. "So we didn't actually change that much, we just changed how we're representing the exact same data."

**Lower allocation rate.** Object pools help with bursts of short-lived objects, with two warnings: the GC will not clean the pool for you, so misuse leaks memory, and objects returned unsanitised can leak one user's personal data into another user's request. Use them last.

**Smaller structs.** Removing four unused fields shrank his example struct from 64 to 40 bytes, because unused fields still hold default values. Reordering the remaining fields to avoid alignment padding (bools together, then int32s, then the int64) took it to 24 bytes, a 62% drop per object. Go's allocator does not reorder fields for you.

## Who should watch?

Engineers running high-throughput Go services with tail latency problems, and anyone who has stared at a pprof graph without a plan. His conclusion is balanced: for most programs the Go GC needs no attention at all.

## Related Conf42 talks

- Liam Conroy Hampton on [memory management in Go](https://www.conf42.com/Golang_2023_Liam_Conroy_Hampton_memory_management) at the same event.
- Marco Marino on [the Go memory model, profiling and optimisation](https://www.conf42.com/Golang_2024_Marco_Marino_performance_memory_optimization) at Conf42 Golang 2024.
- Yashvardhan Kukreja on [profile-guided optimisation](https://www.conf42.com/Golang_2024_Yashvardhan_Kukreja_profileguided_optimization) at Conf42 Golang 2024.

[Watch Nishant Roy's talk](https://www.conf42.com/Golang_2023_Nishant_Roy_heap_optimizations)

[Watch the talk on YouTube](https://youtu.be/q1p4K5se3jc).

## Watch the talk

[Heap Optimizations for Go Systems](https://www.conf42.com/Golang_2023_Nishant_Roy_heap_optimizations) at Conf42 Golang 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

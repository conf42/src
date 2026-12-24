# Go has a garbage collector, and you can still leak memory

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/golang2023/go-memory-leaks-defer-pprof

In short: Liam Conroy Hampton (Microsoft) at Conf42 Golang 2023 on Go memory management, from stacks and heaps to leaky globals, defer and pprof

A garbage collector frees memory nobody references. It does nothing for memory you still reference and never use again. At Conf42 Golang 2023, Liam Conroy Hampton, Senior Regional Cloud Advocate at Microsoft, gives an introductory tour of how Go manages memory, the patterns that leak anyway, and how to catch a leaky function with pprof.

## Why care, if the runtime cleans up?

Liam's reasons are leaks, security holes and slow systems, plus cost: in cloud native environments, memory you waste is memory you pay for. His learning goal for the talk is simple, understand Go's memory model and how to manage memory in it, and he is clear that this is the surface, not the whole ocean.

## Stacks, heaps and goroutines

The refresher covers the two places memory lives. The stack holds local variables and call frames, last in, first out, fast and fixed in size; Liam cites about 8 MB as the default on a typical Linux distribution. Goroutines, Go's lightweight threads that sit a layer above the operating system's, start with far smaller stacks, which is a big part of why spawning thousands of them is cheap. The heap holds dynamically allocated, longer-lived data. It grows and shrinks at runtime, which makes it flexible and slower. Short-lived data on the stack, long-lived on the heap.

Go's model rests on three things: the garbage collector reclaiming memory automatically, goroutines for concurrency, and channels for passing data between goroutines safely, without races or hand-rolled locking. For allocation, `new` gives you a zero-valued variable of a type to use later, and `make` builds slices, maps and channels ready to use straight away.

## How do you leak memory in a garbage-collected language?

A leak, in Liam's definition, is memory that is still referenced but no longer needed, so nothing frees it, and eventually the program crashes or the system crawls. His usual suspects: goroutines that never terminate and keep holding their allocations, global variables assigned once and never touched again, and infinite loops.

The code examples make the global case concrete. A struct with a 100 MB byte slice declared inside `main` is fine: when the function ends, the collector reclaims it. The same 100 MB in a package-level variable stays put after the work is done, because the collector sees it as still reachable. The fix is to give the allocation a local scope. A recursion example with a huge call count makes the same point about runaway growth; the fix there is fewer calls or a controlled loop.

The other habit is `defer`. Open a file, check the error, `defer file.Close()`, and the file is closed when the surrounding function returns, even if it fails halfway. The same goes for sockets and database connections, which Liam flags as a security issue as much as a memory one.

## Playground demos, then pprof

In the Go playground Liam runs two goroutines that print task one and task two, and on the second run task two finishes first, which is the point: no ordering guarantee. A channel example sends 42 from one goroutine and reads it in another, and a pointer example takes the address of an int holding 27 and adds 2 through the pointer to get 29.

The finale is the useful bit. A small program imports `net/http/pprof` with a blank identifier, serves it on port 6060 from a goroutine, and calls a deliberately leaky function in a loop. `go tool pprof` against the heap endpoint, then `top`, puts the leaky function at the top of the list with 91% of the memory, and the number climbs the longer it runs. If you have never opened pprof, this is a two-minute reason to.

## How other languages do it

A short comparison rounds things out. Rust uses ownership and borrowing, so the compiler decides when memory is freed. Python combines reference counting with a cyclic garbage collector that periodically finds unreachable objects. Java, with a stack, a heap and a mark-and-sweep collector, is closer to Go than people expect. Liam describes Go's collector as using a stop-the-world technique; in practice it is a concurrent mark-and-sweep that stops the world only briefly.

## Top tips

Use `defer`. Use the collector wisely: "The garbage collector handles most of it for you," Liam Conroy Hampton said at Conf42 Golang 2023, but churning through lots of short-lived objects still slows a program down. And monitor memory with the tools you have, pprof first.

## Who should watch

Go developers early in their journey, or anyone coming from Java or Python who wants a quick map of where Go's memory goes. Readers who already tune GOGC can skip to the pprof demo.

## Related Conf42 talks

- Nishant Roy on [heap optimisations in Go](https://www.conf42.com/Golang_2023_Nishant_Roy_heap_optimizations) at the same event, the next step after this one.
- Marco Marino on [performance and memory optimisation](https://www.conf42.com/Golang_2024_Marco_Marino_performance_memory_optimization).
- Yashvardhan Kukreja on [profile-guided optimisation](https://www.conf42.com/Golang_2024_Yashvardhan_Kukreja_profileguided_optimization).

[Watch Liam Conroy Hampton's talk](https://www.conf42.com/Golang_2023_Liam_Conroy_Hampton_memory_management)

[Watch the talk on YouTube](https://youtu.be/xDrvwMK9BmQ).

## Watch the talk

[Memory Management in Go: The good, the bad and the ugly](https://www.conf42.com/Golang_2023_Liam_Conroy_Hampton_memory_management) at Conf42 Golang 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

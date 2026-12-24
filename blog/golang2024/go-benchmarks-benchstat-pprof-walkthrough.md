# Why goroutines are cheap, and how benchstat and pprof catch slow code

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/golang2024/go-benchmarks-benchstat-pprof-walkthrough

In short: Marco Marino (ION) at Conf42 Golang 2024 on the Go scheduler, goroutine stacks, and finding slow code with benchmarks, benchstat and pprof

Two pipelines with the same shape, one of them 40% faster, and the reason turns out to be a hand-written loop doing what `strings.ToLower` already does. Marco Marino, a software engineer at ION, uses that example at Conf42 Golang 2024 to walk the full loop of Go performance work: why the runtime makes concurrency cheap, how to write a benchmark that means something, how to compare two runs with benchstat, and how to open the result in pprof until the guilty line is obvious.

It was his first conference talk, and it is pitched at Gophers who have written Go for a while but never sat down with the profiler.

## Why is Go fast at concurrency in the first place?

He starts with a contrast to Java's classic threading, where each Java thread maps to a kernel thread and the OS scheduler decides who runs. In his Java experiment, with 100 threads about 51% of CPU time went into the actual work function; with thousands of threads that share fell to about 27%, the rest lost to context switches. A thousand sleeping Java threads showed up as 1,000 OS threads plus 18 for the JVM. The equivalent Go program needed two.

The difference is Go's M:N scheduler: many goroutines multiplexed onto `GOMAXPROCS` OS threads through per-processor contexts with their own run queues. A context that runs out of goroutines steals work from another, so threads stay busy without the kernel getting involved. On top of that sits CSP: goroutines talking over buffered or unbuffered channels instead of sharing memory behind mutexes, which is why he likes building programs as pipelines.

Memory matters too. OS threads get a fixed-size stack, wasteful for one thread and too rigid for hundreds of thousands. A goroutine starts with roughly 2 KB of stack that grows and shrinks as needed, so there is less state to save on every switch.

A note on scope: the memory model in the title means goroutine stacks here, not the happens-before rules of the Go memory model document.

## How do you write a benchmark worth comparing?

Same machine, a stable environment, and the code under test isolated from everything else. Benchmarks live in `_test.go` files as `BenchmarkXxx(b *testing.B)` functions, and `b.N` is not yours to set: the runtime decides how many iterations it needs.

His trick for comparing two implementations with benchstat is to keep the benchmark function name identical: run it against `RunPipeline1` and save the output as the before file, then swap the call to `RunPipeline2` and save the after file. Run with `-run=x` so no unit tests tag along, and with `-benchmem` so you get bytes and allocations per operation next to nanoseconds per operation.

The benchstat comparison is what started the hunt: the second pipeline was about 40% faster, used about 40% less memory, and made around 86% fewer allocations.

## What does pprof show that benchstat can't?

Benchstat tells you that one version is slower; pprof tells you where. Marco Marino said at Conf42 Golang 2024: "Profiling is the process of keeping track of all the inner functions that your main function runs." Add `-cpuprofile` and `-memprofile` to the benchmark run, open the CPU profile with `go tool pprof`, and `top` lists the most expensive functions. Every stage near the top belonged to the first pipeline.

Then `list` on the slow lowercasing stage shows the culprit line by line: a loop lowering the string one character at a time, around 17 seconds of samples. The fast pipeline calls `strings.ToLower` directly. That still has a cost, but overall it saved almost 5 seconds. The memory profile tells the same story in allocations.

## The fine print he adds at the end

- Store the result of the function under test, or the compiler may optimise the call away and flatter your benchmark.
- pprof samples at a fixed frequency, so short runs can mislead. Raise `-benchtime` (and use `-count`) to collect more samples.
- Watch memory: allocations wake the garbage collector, and GC time is time your code isn't running.
- Design for pipelines of goroutines, and benchmark on a machine without load spikes.

## Who should watch

Go developers who know `go test` but have never compared benchmarks properly or opened pprof. If you already profile weekly, the first half on the scheduler will be familiar, but the benchstat workflow is a neat habit to borrow.

## Related Conf42 talks

- Yashvardhan Kukreja on [profile-guided optimization in Go](https://www.conf42.com/Golang_2024_Yashvardhan_Kukreja_profileguided_optimization) at the same event, the next step once you have profiles.
- Nishant Roy on [heap optimizations in Go](https://www.conf42.com/Golang_2023_Nishant_Roy_heap_optimizations).
- Liam Conroy Hampton on [Go memory management](https://www.conf42.com/Golang_2023_Liam_Conroy_Hampton_memory_management).

[Watch Marco Marino's talk](https://www.conf42.com/Golang_2024_Marco_Marino_performance_memory_optimization)

[Watch the talk on YouTube](https://youtu.be/KRX3pr5iR2E).

## Watch the talk

[Go Performance Unleashed - Memory Model, Profiling and Optimization for your Go apps](https://www.conf42.com/Golang_2024_Marco_Marino_performance_memory_optimization) at Conf42 Golang 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

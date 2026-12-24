# Profile-guided optimization in Go: 2% faster, zero lines changed

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/golang2024/go-pgo-hot-functions-inlining

In short: Yashvardhan Kukreja (Red Hat) at Conf42 Golang 2024 on Go PGO, using production CPU profiles so the compiler inlines only the hot functions

The Go compiler makes its inlining decisions blind: it sees your code, not your traffic. Profile-guided optimization (PGO) fixes that by feeding it a CPU profile from the running program. At Conf42 Golang 2024, Yashvardhan Kukreja, Software Engineer (SRE) at Red Hat, explains why inlining is the optimization that benefits most, and demonstrates PGO on a small markdown-rendering server, with a gain of about 2% from a rebuild alone.

## Why does the compiler need help at all?

He starts from the compiler pipeline (lexer, abstract syntax tree, semantic analysis, intermediate representation, optimization, code generation) and a few classic optimizations: constant folding, loop unrolling, dead-store elimination. Then he narrows in on inlining.

Calling a function costs something every time: a new stack frame, parameters pushed, a jump, a return. Inlining pastes the function body at the call site, which removes that cost and often enables more optimization. His `sum(1, 2)` example becomes `1 + 2` and then simply `3` at compile time.

The catch is that inlining everything bloats the binary. More static instructions means more instruction cache misses, more page faults, and on something the size of a Raspberry Pi, possibly thrashing. Too little inlining and you pay call overhead; too much and you pay for the size. What you want is to inline the hot functions and leave the cold ones alone, and the source code alone cannot tell the compiler which is which.

## Why not instrumentation and benchmarks?

Feedback-driven optimization is not new. The early approach was instrumentation: the compiler injects timers and call counters, you run benchmarks, and the collected data steers the next build. He lists three problems: the instrumented code is bloated, the extra benchmark step makes builds slow, and the benchmarks may not resemble production at all, so the compiler can optimize for the wrong hot path and make things worse.

His one-liner on the alternative: "If you hate benchmarks, don't use them." Sample-based profiling of the real workload needs no extra code in the binary: the kernel interrupts the process at intervals and records the instruction pointer and call stack. PGO is exactly that loop: run in production, collect a CPU profile, rebuild with it.

## What did PGO actually change in the demo?

The demo app is a server with a POST `/render` endpoint that turns markdown into HTML. Building with the `-m` gcflag prints the compiler's inlining decisions, and two calls on the hot path are not inlined, among them `io.ReadAll`, which runs on every single request. Non-leaf functions are often skipped by the default heuristics.

He then runs the PGO-free binary under a load generator, captures a 30-second CPU profile, saves it as `default.pgo`, and rebuilds with `-pgo=auto`. This time the compiler inlines `io.ReadAll`, plus whatever else the profile marks hot inside the libraries. The cost shows up in the binary: the original was roughly 8.5 MB, and the PGO build came out about 0.2 MB larger.

## How big is the win?

Benchmarking both binaries and comparing with benchstat, his slides show a 1.88% improvement, with no change to the code. In the live run the average went from 309 to 301 microseconds per operation. Yashvardhan Kukreja said at Conf42 Golang 2024: "I did not have to change a single line of code and I got this benefit out of the box."

He is upfront that 2% on a toy server under light load is modest, and expects bigger gains on real services with real traffic; that part is his expectation rather than something the talk measures. The more durable lesson is the workflow: profile under realistic load, commit the profile, rebuild, and verify with benchmarks before believing anything.

## Who should watch

Go developers who have heard of PGO and want the reasoning behind it, not just the flag. The first third is a compiler refresher; skip ahead to the demo if you already know what inlining costs. The code is on his GitHub, linked from the slides.

## Related Conf42 talks

- Marco Marino on [benchmarking and profiling Go with benchstat and pprof](https://www.conf42.com/Golang_2024_Marco_Marino_performance_memory_optimization) at the same event, which is where your `default.pgo` comes from.
- Nishant Roy on [heap optimizations in Go](https://www.conf42.com/Golang_2023_Nishant_Roy_heap_optimizations).
- Jesus Espino on [squeezing performance out of Go functions](https://www.conf42.com/Golang_2023_Jesus_Espino_squeezing_function).

[Watch Yashvardhan Kukreja's talk](https://www.conf42.com/Golang_2024_Yashvardhan_Kukreja_profileguided_optimization)

[Watch the talk on YouTube](https://youtu.be/8yrhrtZOfgM).

## Watch the talk

[From Slow to Go: Boosting your code with Profile-Guided Optimization](https://www.conf42.com/Golang_2024_Yashvardhan_Kukreja_profileguided_optimization) at Conf42 Golang 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

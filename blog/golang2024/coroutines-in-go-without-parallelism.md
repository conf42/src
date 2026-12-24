# Coroutines in Go, from 190 ns channel switches to 20 ns

Conf42 Blog, 2026-12-15. https://www.conf42.com/blog/golang2024/coroutines-in-go-without-parallelism

In short: Raghav Roy (VMware) at Conf42 Golang 2024 on full coroutines, building them from goroutines and channels, and runtime changes that make switches ~10x faster

Go has goroutines, channels and a scheduler that made concurrency feel cheap, yet it has no coroutines. At Conf42 Golang 2024, Raghav Roy, R&D Software Engineer at VMware who works on the ESXi hypervisor, explains what a full coroutine is, builds one out of goroutines and channels in a few dozen lines, and walks through the runtime changes that take a switch from about 190 ns down to 20.

It is a concepts talk with code, closely following Russ Cox's research post Coroutines for Go, which Raghav credits openly. If you read that post and want a guided tour with history, this is it.

## What is a coroutine, exactly?

A subroutine can do two things: suspend itself to call another function, or terminate and return to its caller. A coroutine can also suspend itself and hand control back to whoever resumed it, keeping its local variables and its place. Raghav's framing: functions that return multiple times and keep their state.

His example is comparing two binary trees. The usual answer traverses both, collects values, then compares. With coroutines, two visitors walk the trees in order, each yielding one value at a time, and the comparison loop checks them pairwise in a single pass.

## Where did the idea come from?

1958, the COBOL compiler and punched cards. The lexer (the basic symbol reducer) ate cards and wrote tokens to tape, then the parser (the name reducer) read the tape and wrote another one, leaving a stack of tapes nobody needed. Melvin Conway's insight was that the two could just pass control back and forth, which gave a one-pass compiler. Raising the level of abstraction made things cheaper, a negative-cost abstraction.

So why did coroutines not take over? No agreed definition for years (Marlin's doctoral thesis later became the reference), and ALGOL 60's stack-based block scope, which turns coroutines into side stacks that start to look like heavy multithreading.

## Why are Python's and Kotlin's coroutines not full ones?

Raghav classifies them on three axes. Symmetric (one transfer operation) versus asymmetric (resume and yield); asymmetric is enough, because it can implement symmetric and is easier to write. First-class versus constrained: you should be able to store, pass and return a coroutine. And stackfulness: a stackful coroutine can yield from inside nested calls. Python's and Kotlin's are stackless, so only the top frame can yield, which is why they are not full coroutines.

The Go motivation is Rob Pike's Lexical Scanning in Go talk, where lexer and parser ran as goroutines connected by a channel. Goroutines brought parallelism nobody asked for, and with it races. "Coroutines provide concurrency without parallelism," Raghav Roy said at Conf42 Golang 2024. When one runs, the others do not.

## Building coro.New from parts you already have

The construction uses two unbuffered channels, cin and cout. coro.New starts a goroutine blocked on cin and returns resume, which sends on cin and waits on cout. yield is the mirror image: send on cout, wait on cin. Only one side ever runs, so there is still no parallelism. Ten goroutines from go statements add ten parallel flows; ten coro.New calls add ten control flows and leave parallelism at one.

Then the edge cases. Resuming a finished coroutine would deadlock, so a running flag is cleared when the function returns, and with only one side running, that shared flag cannot race. A panic inside the coroutine would leave the caller blocked forever, so a deferred function notices running is still true and passes the panic out through cout. And a caller that leaves early needs a cancel function that sends a special error into cin, which yield turns into a clean shutdown.

## How fast can it get?

The numbers come from Russ Cox's measurements on a 2019 MacBook Pro. Channel-based coro.New took about 190 ns per switch, the same order as a goroutine switch. Having the compiler mark send-receive pairs so the runtime fuses them and jumps straight to the other coroutine, skipping the scheduler, cut that to about 118 ns, 38% faster. A direct coroutine switch in the runtime, no channels at all, took 20 ns, roughly 10x faster than the original.

## Who should watch?

Go developers who like knowing why the runtime works the way it does, and anyone who has written a goroutine-plus-channel pipeline that was really just an iterator in disguise. Then read Russ Cox's post, top of Raghav's reference list.

## Related Conf42 talks

- Piyush Verma on [Go concurrency primitives](https://www.conf42.com/Golang_2021_Piyush_Verma_concurrency_primitives) at Conf42 Golang 2021.
- Jesus Espino on [dissecting slices, maps and channels](https://www.conf42.com/Golang_2022_Jesus_Espino_dissecting_slices_maps_channels).
- Chinmay Naik on [Go concurrency in a gigabyte-scale data pipeline](https://www.conf42.com/Golang_2024_Chinmay_Naik_concurrency_gigabyte_realworld).

[Watch Raghav Roy's talk](https://www.conf42.com/Golang_2024_Raghav_Roy_coroutines)

[Watch the talk on YouTube](https://youtu.be/NqdDgxP7rsE).

## Watch the talk

[Coroutines and Go](https://www.conf42.com/Golang_2024_Raghav_Roy_coroutines) at Conf42 Golang 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

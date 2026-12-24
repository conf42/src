# From Runnable to CompletableFuture, Java concurrency stopped being scary

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/enterprise2021/completablefuture-ends-java-callback-fear

In short: Dmitry Vinnik (Facebook) at Conf42 Enterprise Software 2021 on Java concurrency from threads to CompletableFuture, with Fresco, Spectrum and Litho

Many Java developers met concurrency through `Thread` and `Runnable`, got burned, and went back to single-threaded code. At Conf42 Enterprise Software 2021, Dmitry Vinnik, developer advocate on Facebook's open source team, makes the case that the APIs have moved on, and walks from threads through the JDK 5 concurrency utilities and `Future` to `CompletableFuture`, using Facebook's Android libraries Fresco, Spectrum and Litho as examples.

It's an accessible tour aimed at developers who avoid concurrency, not a Loom-era performance deep end.

## Why bother with concurrency at all?

His motivations are the familiar trio: multi-core machines, microservices everywhere, and cloud providers handing you as many cores as you'll pay for. Idle cores are waste, frozen UIs are bad UX, and safe abstractions make multithreading easier. Vinnik's framing is blunt.

"Concurrency is a new reality. Concurrency is the reality," Dmitry Vinnik said at Conf42 Enterprise Software 2021.

He doesn't pretend it's free: thread safety, race conditions, liveness, testing, and the fact that adding threads rarely gives a linear speed-up. He compares concurrency to sharks: frightening mostly because we don't know them well, a feeling he says Brian Goetz's Java Concurrency in Practice cured for him.

## Design for concurrency even if you never use it

The most practical advice comes early. Even a single-threaded app benefits from being designed as if it weren't: design by contract, aim for immutable and atomic objects, and avoid temporal coupling, where an object's state depends on the order you called its methods. His example is an HTTP request object whose response appears only after a particular call.

He also separates three forms of multithreading with coffee. Concurrent: John codes and drinks coffee on one core by switching between them. Parallel: ambidextrous Jenny does both at once on two. Asynchronous: Henry keeps bringing fresh coffee without interrupting anyone, fire and forget.

## What JDK 5 gave us

`Runnable` takes no input, returns nothing and throws nothing, and gives you little control; Fresco's adapter still uses one with Android's run-on-UI-thread call to refresh images. JDK 5 brought `ThreadLocal` (good for confining resources such as date formatters, with memory leak risks), atomics (because `i++` is three operations, not one), and thread-safe collections such as `ConcurrentHashMap`. In the Spectrum demo, a concurrent map stops duplicate image transcodes without wrapping everything in a `synchronized` block.

## Futures and executors, and where they fall short

`Callable` adds a return value and an exception; `Future` holds a result that arrives later; the executor framework manages thread pools so you don't call the many-argument `ThreadPoolExecutor` constructor yourself. Vinnik runs through the factories: single thread for experiments, cached for many small tasks like a crawler, fixed for heavy calculation, scheduled for cron-style work, and work-stealing.

Then the pitfalls: `get()` blocks, so always pass a timeout; you can't chain results; you can't combine futures; and exception handling splits into interrupted, execution and timeout cases.

## CompletableFuture fixes the chain

`CompletableFuture` implements `CompletionStage`, which adds what `Future` lacked. Start work asynchronously and chain a transformation onto the result (brew the coffee, then drink it when ready). Complete a future yourself or take a default if it's not done (give me the espresso if the latte isn't ready). Wait on all or any of several futures (run a WebDriver test in Firefox, Chrome and IE at once). Combine two results before continuing (two teams' API requests both filed before you start). And handle errors with an `exceptionally` stage that reads like try/catch rather than a separate code path. The Litho demo uses a run-async call to change a text component and rebuild the UI on another thread.

## Who should watch

Java and Android developers who still reach for raw threads, or who avoid concurrency entirely. Developers fluent in reactive streams can skip it.

## Related Conf42 talks

- Nicolas Frankel on [going from imperative to reactive](https://www.conf42.com/Enterprise_Software_2021_Nicolas_Frankel_imperative_reactive) at the same event.
- Piyush Verma on [Go concurrency primitives](https://www.conf42.com/Golang_2021_Piyush_Verma_concurrency_primitives), for comparison with goroutines and channels.
- Grace Jansen on [reacting to an event-driven world](https://www.conf42.com/Enterprise_Software_2021_Grace_Jansen_event_driven_world).

[Watch Dmitry Vinnik's talk](https://www.conf42.com/Enterprise_Software_2021_Dmitry_Vinnik_concurrency)

[Watch the talk on YouTube](https://youtu.be/it0Zo5QhlQk).

## Watch the talk

[Back to the CompletableFuture: Concurrency in Action](https://www.conf42.com/Enterprise_Software_2021_Dmitry_Vinnik_concurrency) at Conf42 Enterprise Software 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

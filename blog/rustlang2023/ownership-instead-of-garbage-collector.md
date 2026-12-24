# Rust's ownership rules, explained from the memory leak up

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/rustlang2023/ownership-instead-of-garbage-collector

In short: David Oyinbo (HeySummit) at Conf42 Rustlang 2023 on how ownership and borrowing replace both manual frees and the garbage collector

Every systems language has to answer one question: who frees the memory? At Conf42 Rustlang 2023, David Oyinbo, Senior Frontend Developer at HeySummit, walks through Rust's answer for people who know the other two. C++ makes you call `delete` yourself; garbage-collected languages do it for you at a time of their choosing. Rust's ownership and borrowing system does neither, and the compiler enforces it.

It is an introductory talk, and a tidy one: a leak, a fix, a comparison with TypeScript, a threading example, then a tour of the optimisations the compiler does so you don't have to.

## Why not just use a garbage collector?

David starts with a C++ snippet that allocates on the heap and never frees. Wrap the allocation in a `while (true)` and you have a crash on a timer. The consequences he lists are the familiar ones: less available memory, slower execution, crashes, resource saturation and code that's painful to maintain.

The garbage collector fixes the leak and adds three problems of its own: runtime overhead, unpredictability and resource spikes when it decides to run. That makes it a poor fit for low-latency work such as games, which is why those teams historically stayed with C++ and manual memory management. Rust's pitch is the third option: no collector, no manual frees, and you can still drop a value yourself if you want to.

## Own it, or borrow it

The core rule fits on a sticky note. As David said at Conf42 Rustlang 2023: "Any data I own, the moment I'm going out of scope, I'm going to destroy them basically and deallocate the memory."

His examples make the consequences concrete. Pass a `String` into a function by value and it moves; the function drops it when it returns, and touching the original afterwards is a compile error ("value has already been moved"), not a dangling pointer at runtime. Pass a reference instead, as in his `calculate_length` example, and the function only borrows: it doesn't own the value, so it doesn't free it, and the caller can keep using the string.

## The TypeScript comparison is the best part

The section worth the evening is a small `User` class with a `set_age` method. In TypeScript, he wants one function that must not modify the user and another that may. `Object.freeze` stops the first function from mutating it, and then breaks the second one too, because frozen is frozen for everyone.

In Rust the intent lives in the signature. A function that takes `&User` cannot mutate it, and the code won't compile if it tries; a function that takes `&mut User` can. David's point: you can tell what each function will do to your data without reading its body, which the TypeScript version can't promise.

## What about threads?

Moving a value into a spawned thread with the `move` keyword works for one thread. Add a second, and the compiler points out that the first thread already took ownership. The fix he shows is `Arc`, the atomically reference-counted pointer: clone it once per thread, move each clone in, and ownership is shared safely.

## What the compiler does for you

The second half covers optimisations Rust applies largely without your help:

- **Zero-cost abstractions**: ownership itself costs nothing at runtime. David also argues that Rust iterators are at least as fast as the loop you would write by hand, where in Java or C# the hand-written loop usually wins.
- **`#[inline]`**: a hint to copy a function body to the call site. The compiler may ignore it depending on function size, optimisation level and target; it pays off for small, frequently called functions.
- **Constant propagation**: with `const` values, an expression like `2 * radius * PI` can be computed at compile time.
- **`const` and `static`**: both feed the optimiser. One detail to correct when you watch: the talk says a `static` lives on the heap, but statics sit in the binary's static memory for the whole run of the program.

He closes with where Rust already runs: Redox OS and Tock OS, Microsoft rewriting core Windows libraries, Actix and Rocket for web servers, plus databases, games, embedded, blockchain and networking.

## Who should watch

Developers coming from TypeScript, Java or C# who keep hearing about the borrow checker and want the why before the how. Experienced Rustaceans will know all of it, though the TypeScript-versus-Rust mutability example is a handy one to borrow (pun accepted) for teaching.

## Related Conf42 talks

- Tim McNamara on [getting the most from zero-cost abstractions](https://www.conf42.com/Rustlang_2022_Tim_McNamara_maximum_benefit_zerocost_abstractions) at Conf42 Rustlang 2022.
- Ovidiu Ionescu on [Rust for Java programmers](https://www.conf42.com/Rustlang_2023_Ovidiu_Ionescu_java_programmers_personal_perspective) at the same event.
- Vishnu Chilukoori and Srikanth Gangarapu on [fearless programming](https://www.conf42.com/Rustlang_2024_Vishnu_Chilukoori_Srikanth_Gangarapu_empowering_fearless_programming) at Conf42 Rustlang 2024.

[Watch David Oyinbo's talk](https://www.conf42.com/Rustlang_2023_David_Oyinbo_building_safe_fast_software_future)

[Watch the talk on YouTube](https://youtu.be/BE4hjv5IgvI).

## Watch the talk

[Unlocking the Power of Rust: Building Safe and Fast Software for the Future](https://www.conf42.com/Rustlang_2023_David_Oyinbo_building_safe_fast_software_future) at Conf42 Rustlang 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

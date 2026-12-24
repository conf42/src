# Rust for Java programmers: what Rust has that Java doesn't

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/rustlang2023/rust-for-java-programmers-personal-perspective

In short: Ovidiu Ionescu (Ahold) at Conf42 Rustlang 2023 on why Rust's affine types are its one real novelty over Java, and why enterprise adoption is a social problem.

Rust promises what Java promised in the 1990s: a better C++ with memory management done for you. At Conf42 Rustlang 2023, Ovidiu Ionescu, Full Stack Developer at Ahold, compared the two languages from a Java programmer's chair and landed on one thing Java simply doesn't have: affine types. Everything else, he argues, is a familiar hype cycle.

## Haven't we heard this pitch before?

Ionescu opens with a list of past predictions that aged badly, from object-oriented XML to blockchains, and with a hardware example: vacuum tubes gave way to transistors, and the future may now be nanoscale vacuum tubes. In his words, "we're moving in a spiral, getting the same problems from a slightly different point of view."

Then the Java comparison. Java arrived as a simplified C++ with a garbage collector and a virtual machine, and you could still leak database connections and crash when moving between vendors' hardware. Rust arrives as a better C++ with memory managed by the type system instead of a collector. He is just as frank about the reality checks: the borrow checker makes you think about memory management a lot, and a buggy allocator can still crash Rust code. He also admits that years ago he saw Rust's first FOSDEM presentation, found it so bad that he decided Rust was a waste of time, and has changed his mind since.

## What does Rust have that Java doesn't?

Affine types, in plain English: you can use a variable at most once. He demonstrates three consequences in the Rust playground, with the compiler doing the telling:

- **Ownership.** Assign a string from `a` to `b`, then print `a`, and compilation fails because `a` has moved. Pass a variable to a function and the function takes ownership too. All of this is checked at compile time, so there are no tests to write for it.
- **Closed files stay closed.** Write to a file, pass it to a function that consumes it, then try to write again: the compiler says the file has been dropped. The same trick helps with state machines where steps must happen in order. His mental model is money: if you hand it over, you no longer have it.
- **Borrowing.** You can borrow a reference read-only as often as you like, but a mutable borrow is exclusive. "So multiple reads or only one write." Two mutable references to the same string fail at compile time, and so does mixing a mutable one with a read-only one.

Ionescu calls this "a completely novel way of doing memory management", novel in the sense that a popular language finally ships it. He is careful about the terminology: Rust has affine types, not linear ones, though from the discussion groups he thinks the core team is considering the latter.

## Why enterprise Java is hard to replace

The second half is the part most Rust talks skip. Enterprise Java, in his description, is services calling services with JSON, security checks and compliance on top, plus lots of caches that go wrong and configuration that is never tested enough. Nobody writes pure Java there; they write Spring, a stack of annotations that buys logging, security and more without hand-written code. He notes that few people can tell you exactly what `volatile` does, and with Spring "Spring takes care of all the magic for you."

Rust's web frameworks are not there yet. He wrote an application in Actix, came back two years later and found it no longer compiled against the new version. He went to Hyper instead, which is lower level, and found that rebuilding what Spring gives for free (security, metrics, connection pooling, load balancing) was the hardest part of the exercise, and that it made him appreciate Spring for the first time.

His conclusion is that the obstacle to replacing Java with Rust is not technical but social: you may be the Rust expert, but your colleagues are the ones on call. One observation from his own career: the older programmers, who remember life before garbage collectors and virtual machines, are the most open to Rust.

## Who should watch

Java and Kotlin developers who keep hearing that they should learn Rust and want an honest, sceptical walkthrough with live compiler errors, plus anyone deciding whether Rust belongs in an enterprise stack. If you already write Rust daily, the ownership section is a refresher, but the Spring comparison is worth the time.

## Related on Conf42

- [Shriram Balaji (Microsoft)](https://www.conf42.com/Rustlang_2024_Shriram_Balaji_unlinked_rustc_symbols) on what rustc hands to the linker, for the layer under the borrow checker.
- [Deepu K Sasidharan (Auth0)](https://www.conf42.com/Rustlang_2024_Deepu_K_Sasidharan_kubernetes_containerless_webassembly) on Rust and WebAssembly as an alternative to containers, a different take on shipping without a heavy runtime.

[Watch Ovidiu Ionescu's talk](https://www.conf42.com/Rustlang_2023_Ovidiu_Ionescu_java_programmers_personal_perspective) on the Conf42 site.

[Watch the talk on YouTube](https://youtu.be/huKvsVp9xIs).

## Watch the talk

[Rust for Java Programmers - a Personal Perspective](https://www.conf42.com/Rustlang_2023_Ovidiu_Ionescu_java_programmers_personal_perspective) at Conf42 Rustlang 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

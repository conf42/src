# A lazy tester, a Java prototype, and a testing language in Rust

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/rustlang2023/tester-writes-a-language-in-rust

In short: Atmaram Naik (Sedin Technologies) at Conf42 Rustlang 2023 on writing Journey, a scripting language for test data, mocks and load tests, in Rust

Testers repeat the same chores all day: create test data, poke an API, stand up a fake for a third-party service. At Conf42 Rustlang 2023, Atmaram Naik, Test Manager at Sedin Technologies, tells how automating those chores turned into the Journey programming language and its compiler, corr, written in Rust by someone who had never written Rust before. It has since been used at his past and present employers for test data, service virtualization and load testing.

The talk is a project story with demos, not a language-design lecture, and it is candid about what went wrong along the way.

## What does Journey actually do?

The demo uses a to-do REST API on localhost. Running the `create to do` command, the tool stops and asks for a title of type string, then creates the item. `get all to dos` prints the list. `create multiple to dos` asks how many, then whether you want random names, and fills the server with a dozen entries.

The trick is what Atmaram calls correlation. A script refers to `title` without defining it, and the runtime asks whoever invoked the command. As he said at Conf42 Rustlang 2023: "Whatever is not known it will ask the user." Types are checked too: declare an `id` as a positive integer, type text, and it asks again. The create script is eight lines; the list script is six, using a `matching body object result` clause to capture the response.

The reveal at the end: the to-do server itself is written in Journey. It listens on port 9001, matches requests, keeps the to-dos in a temporary variable and responds with 201, 200 or 404. That is the service virtualization feature in miniature.

## Why did the Java version have to go?

The first pilot was plain Java and entirely config-driven: commands were folders and files in a fixed structure, and even control structures lived in config. Colleagues liked the idea and used it on a real project, but the feedback was consistent: commands were hard to write, you had to learn the conventions, everyone needed the right Java version installed, and the tool was restrictive.

So he switched from config-driven to code-driven commands, which meant writing a language, and wrote down what its host language needed: native cross-platform binaries for Mac, Windows and Debian, memory safety for a highly programmable tool, high concurrency for mock servers and load tests, good CLI libraries, systems-level reach, little or no GC footprint (load tests care about every virtual user), and type safety.

## Why Rust over C++ and Go?

All three passed the native-binary, concurrency and CLI-library checks. The difference was enforcement. In C++ memory safety is the programmer's job. Go is memory safe but lets you escape it, and its garbage collector periodically scans the heap. Rust is memory safe, forces it on you through the borrow checker, and has no GC. Rust won despite his inexperience with it.

## What did the project look like?

Three crates and one plugin: corrs, a WebSocket server so commands could be triggered from messaging apps; corr, the compiler that builds distributable packages; a library holding the parsing and execution logic; and an IntelliJ IDEA plugin written in Kotlin for syntax support.

Features came and went with demand. One employer's product integrated with third-party systems that had poor sandboxes, so he added service virtualization and used it to fake more than ten of them. Test data went straight into databases. A WebSocket load-testing need arrived, and because the tool already ran on Tokio's event loop, spawning scripts as virtual users was a small step. corrs was removed for low adoption. A CI/CD pipeline builds a Homebrew formula, Windows installers and Debian installers, because his teams used all three platforms.

## How was Rust as a first-timer?

Honest answer: the usual fights with the compiler, then reward. He needed nightly for some language features and libraries, and where crates were missing or immature he wrote quick ones himself, such as async-rdbc. The stack: nom for the parser and AST, Tokio, hyper, serde and serde_json, clap, futures, async-trait, async-recursion, fake for generated data and mockito for test doubles. Unit, integration and end-to-end tests were the safety net for a side project he might not touch for months; the demo run shows 263 passing.

His verdict, as he said at Conf42 Rustlang 2023: "The feared learning curve with Rust had a minimal impact as the programming settles."

## Who should watch

Testers and QA engineers who script their way out of repetitive work, and anyone weighing Rust for a first real project. If you want parser theory, look elsewhere; if you want to see how a side project survives real users, this is a good half hour.

## Related Conf42 talks

- Jim Lynch on [learning Rust by building CLI tools](https://www.conf42.com/Rustlang_2023_Jim_Lynch_building_cli_tools) at the same event.
- Adelina Simion and Andy Kuszyk on [load testing with F1](https://www.conf42.com/Golang_2022_Adelina_Simion_Andy_Kuszyk_load_testing_f1) at Conf42 Golang 2022.
- Ovidiu Ionescu on [Rust for Java programmers](https://www.conf42.com/Rustlang_2023_Ovidiu_Ionescu_java_programmers_personal_perspective) at Conf42 Rustlang 2023.

[Watch Atmaram Naik's talk](https://www.conf42.com/Rustlang_2023_Atmaram_Naik_journey_programming_tester)

[Watch the talk on YouTube](https://youtu.be/BdD8RcNayps).

## Watch the talk

[A journey of Journey Programming Language written in Rust by Tester](https://www.conf42.com/Rustlang_2023_Atmaram_Naik_journey_programming_tester) at Conf42 Rustlang 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

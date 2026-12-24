# Why Rust fits data pipelines, and what a log parser shows

Conf42 Blog, 2026-12-15. https://www.conf42.com/blog/rustlang2024/rust-for-data-engineering-pipelines

In short: Vishnu Chilukoori (Amazon) and Srikanth Gangarapu (AT&T) at Conf42 Rustlang 2024 on Rust for data engineering, from Rayon pipelines to a zero-copy log parser

If your data pipeline spends its life parsing, validating and moving bytes, Rust has a case to make. At Conf42 Rustlang 2024, Vishnu Chilukoori (Lead Data Engineer, Amazon) and Srikanth Gangarapu (Lead Big Data Engineer, AT&T) tour the language features that matter for data work and close with a log-parser case study built on zero-copy parsing and Rayon.

This is an overview talk, and it says so by its structure: a feature list, a list of application areas, then the data engineering angle. Treat it as a map, not a benchmark.

## Four features, mapped to pipeline problems

Chilukoori opens with the pitch. Rust offers performance "on par with C and C++" while preventing common memory errors. He then walks through ownership (every value has a single owner), borrowing and lifetimes (references stay valid), pattern matching (which he likens to a switch statement on steroids) and traits (shared behaviour, like interfaces elsewhere). Cargo and Clippy get a mention for tooling.

For data engineers the interesting part is what these features are said to buy. Strong typing helps keep data intact through the extract, transform and load stages. Compile-time checks let you encode validation rules before anything runs. Pattern matching makes awkward nested structures and malformed input easier to handle.

## Where Rust already shows up

Gangarapu covers the application areas: operating systems such as Redox, device drivers, WebAssembly in the browser, command-line tools, and async networking with Tokio, with Actix and Rocket named for web servers. The relevance to data teams is the CLI and async items. Fast tools for sorting, filtering and aggregating large files, and servers that hold many connections open at once, are both everyday pipeline plumbing.

## Rayon and Tokio do the heavy lifting

On pipelines, the speakers lean on two libraries. Rayon makes parallel processing straightforward, so a sort, filter or aggregate can use every core. Tokio handles async I/O, so a system reading streams, they give stock-market analysis and IoT sensor monitoring as examples, can take in data without blocking.

They also point at custom data formats, where Rust's control over memory layout lets you design compact representations, and at parsing data in place to keep memory overhead down.

## The log-parser case study

The concrete example is deliberately simple: imagine gigabytes of log files every day. Traditional methods, Gangarapu says, "often struggle with large volumes of log data". The Rust version parses data in place with zero-copy techniques, splits the files across all CPU cores using Rayon, and stores the results in custom data structures. The result, in the speakers' words, is "a fast, reliable log parser that scales effortlessly".

Be aware that the talk presents this as a design sketch. There are no throughput numbers, no comparison against another language and no production figures, so do not expect a benchmark. What you get is a clear recipe you could prototype in an afternoon.

## Who should watch

Data engineers who live in Python or Spark and are curious why people keep suggesting Rust for the hot path. It is a good first talk on the subject. If you already write Rust daily, you will mostly nod along, and the log-parser section is the only part you may want to pause on.

For a different Rust-adjacent topic, see [Andrey Makarov (Islamic Coin) on Rust and WASM](https://www.conf42.com/Rustlang_2024_Andrey_Makarov_wasm_assembly_code_web), or [Suraj Modi (Uber) on exponential backoff](https://www.conf42.com/Rustlang_2024_Suraj_Modi_system_resilience_backoff_computing) for what to do when the downstream your pipeline calls starts failing.

[Watch Vishnu Chilukoori and Srikanth Gangarapu's talk](https://www.conf42.com/Rustlang_2024_Vishnu_Chilukoori_Srikanth_Gangarapu_empowering_fearless_programming)

[Watch the talk on YouTube](https://youtu.be/f3w8cwjOzBo).

## Watch the talk

[Empowering Fearless Programming and Data Engineering](https://www.conf42.com/Rustlang_2024_Vishnu_Chilukoori_Srikanth_Gangarapu_empowering_fearless_programming) at Conf42 Rustlang 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

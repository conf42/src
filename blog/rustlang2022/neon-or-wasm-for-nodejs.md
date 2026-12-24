# Neon or WebAssembly? Two ways to put Rust under Node.js

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/rustlang2022/neon-or-wasm-for-nodejs

In short: Dmitry Kudryavtsev (Forter) at Conf42 Rustlang 2022 on speeding up Node.js with Rust native modules via Neon versus WebAssembly

Rust can speed up a Node.js service in two quite different ways, and the right one depends less on raw speed than on where the code has to run. Dmitry Kudryavtsev, Senior Software Engineer at Forter, compares them at Conf42 Rustlang 2022: native modules built with Neon, and Rust compiled to WebAssembly with wasm-bindgen, measured on the same recursive Fibonacci and then weighed on reusability, ergonomics, standard library access, portability and browser support.

## Why bring Rust into JavaScript at all?

JavaScript is everywhere, from the browser to Node.js on the backend to desktop apps via Electron and Tauri, and it is not going away. It is also slow at CPU-bound work like image processing or 3D rendering. Native modules have long been the escape hatch, traditionally in C or C++. His case for Rust over them: modern tooling with Cargo, a rich standard library, and memory safety, so no segfaults.

## Path one: a native module with Neon

Neon is the glue layer between the two worlds. The Rust side has the plain Fibonacci function, then a glue function that converts JavaScript numbers into Rust types and the result back, then a main that exports it to JavaScript under a name of your choosing. The neon team's cargo-cp-artifact tool builds a dynamic library wrapped in the Node API, and from JavaScript you simply require it and call it like any other function.

## Path two: WebAssembly

WebAssembly is a portable binary format, executed by a VM that ships in every major browser and in Node.js. It can be written directly in AssemblyScript, but the interesting part is that it is a compilation target for languages like Rust. With wasm-bindgen the Rust version is the same function plus one macro.

## What did the benchmark show?

He ran each version with hyperfine, three warm-ups, taking the mean:

| Fibonacci | Node.js | Native Rust | Rust Wasm |
|---|---|---|---|
| 30th | 165.2 ms | 161.5 ms | 163 ms |
| 44th | 5.846 s | 2.271 s | 3.286 s |
| 46th | 15.038 s | 5.721 s | 8.317 s |

At small inputs there is no difference worth the effort. At the heavy end native Rust took about 60% less time than Node.js and Wasm about 45% less. Then the honest conclusion. Kudryavtsev said at Conf42 Rustlang 2022 that "benchmarks like this are useless." They prove a point; run your own against your real workload before adding a native build to your pipeline.

## So which one?

His comparison, in order:

- **Performance:** native wins, as native beats any VM. Wasm is still fast and a good middle ground.
- **Reusability:** it is complicated. A native Rust library can be reused through FFI from Java or Swift on mobile; Wasm only runs where there is a Wasm VM.
- **Ergonomics:** Wasm. wasm-bindgen converts basic types for you, while Neon needs a hand-written glue layer that gets messy with error handling, because JavaScript values can be anything.
- **Standard library:** native. Wasm has no file system, networking or OS access. WASI is the proposal to fix that and was still in development; embedding a virtual file system does not help with dynamic files on disk.
- **Portability:** Wasm. Native modules are tied to the host architecture, so a build from an M1 MacBook will not run on an x86_64 Windows machine. Compile them in the target environment, for example the same Alpine Docker image you run in production.
- **Browser:** Wasm only. Native modules work in Node.js because of N-API; browsers have no FFI.

His two mental models sum it up. Native modules extend your Node.js code with things JavaScript cannot do well. Kudryavtsev said at Conf42 Rustlang 2022: "webassembly is meant to replace non performant Javascript code." Image manipulation or heavy visualisation in the browser is the classic case.

## Who should watch

Node.js developers with a hot function they would like to make faster, and Rust developers asked to help them. It is a clear, short decision guide; the blog posts it is based on carry the code and the GitHub repos.

## Related Conf42 talks

- Andrey Makarov on [using Rust and WASM](https://www.conf42.com/Rustlang_2024_Andrey_Makarov_wasm_assembly_code_web) at Conf42 Rustlang 2024.
- Lorenzo Pieri on [the Node.js event loop](https://www.conf42.com/JavaScript_2023_Lorenzo_Pieri_nodejs_eventloop_fairytale), for why CPU-bound work hurts Node in the first place.
- Thorsten Hans on [going serverless with WebAssembly](https://www.conf42.com/Golang_2024_Thorsten_Hans_serverless_webassembly) at Conf42 Golang 2024.

[Watch Dmitry Kudryavtsev's talk](https://www.conf42.com/Rustlang_2022_Dmitry_Kudryavtsev_supercharge_nodejs)

[Watch the talk on YouTube](https://youtu.be/yoNoEKZXgMY).

## Watch the talk

[🚀 Supercharge your Node.JS with Rust](https://www.conf42.com/Rustlang_2022_Dmitry_Kudryavtsev_supercharge_nodejs) at Conf42 Rustlang 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

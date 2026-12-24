# From Hello Wasm to the pitfalls: Rust in the browser

Conf42 Blog, 2026-12-15. https://www.conf42.com/blog/rustlang2024/rust-wasm-hello-world-to-pitfalls

In short: Andrey Makarov (Islamic Coin) at Conf42 Rustlang 2024 on building a Rust WebAssembly app with wasm-pack and wasm-bindgen, and the JavaScript boundary costs

The cheapest way to make Rust and JavaScript cooperate is to cross the border rarely. At Conf42 Rustlang 2024, Andrey Makarov, Senior Fullstack Software Engineer at Islamic Coin, walks from a Hello World through wasm-pack and wasm-bindgen to DOM access, error handling and the limits of WebAssembly, and keeps returning to one rule: minimise the calls between Wasm and JS.

Makarov has written JavaScript for over ten years and Rust for about the last year and a half, building backend services for his company's mobile app. That mix shows. He explains Wasm to Rust developers who may not know the browser side, and he is candid when he has not tried a tool.

## Why a Rust developer should care

His case is practical. You reuse existing skills to build web applications that used to be JavaScript territory. Wasm runs compute-heavy work faster than JavaScript, and Rust compiles to it without a garbage collector. It works in every modern browser, and he checks caniuse.com to show that only Internet Explorer is left out. He stresses that Wasm "complements JavaScript, not replace it".

His examples of good fits: games (Doom running in a browser), console emulators, neural network work (he notes TensorFlow has Wasm support), video filters applied without uploading the file, large graphs calculated on the client, and cryptography or archiving.

## The toolchain, step by step

The live-coding portion is a plain recipe. Add the Wasm compile target, install wasm-pack, create a library crate, and set the crate type to a dynamic library, because the build does not work without it. Add wasm-bindgen (version 0.2 at the time), mark a function for export, build with one command, and serve the output from any static server.

The build produces JavaScript wrappers, TypeScript definitions and the `.wasm` binary. In the browser you import the generated JS file, call `init` first, and then call your Rust function, in his example `greet`.

He splits the tooling cleanly: wasm-pack automates the build and produces an npm-compatible package with TypeScript types, while wasm-bindgen generates the glue between the languages, including serialisation of complex types. js-sys and web-sys expose JavaScript and browser APIs, so Rust can read an input, create a div and append it to the DOM.

## Making the binary smaller

Binaries can be large, which hurts download time. He lists wasm-opt to strip unused code, wee_alloc as a minimalist allocator, and Twiggy to analyse what takes space. He says that with wee_alloc, in his example, the file shrinks "almost three time", and admits he has not used Twiggy himself.

## The honest list of limits

His closing section is the one to bookmark:

- Large binaries: remove unused code and use the tools above.
- Debugging is hard: use wasm-bindgen to generate source maps.
- Limited support for some web APIs: fall back to intermediate JavaScript.
- Calls between Wasm and JS can be slow when frequent: batch them, pass what you need at once, or use a shared buffer.
- Multithreading support is limited: use web workers and coordinate with messages.

Errors on the Rust side come back as a normal `Result`, and on the web side you wrap the call in try/catch. He also says integration should work the same with React, Vue or any other framework.

## Who should watch

Rust developers who have never shipped Wasm, and JavaScript developers wondering where a Rust module would actually help. The Hello World is basic by design, so a seasoned Wasm user will mostly want the limits section.

Next, try [Vishnu Chilukoori and Srikanth Gangarapu on Rust for data engineering](https://www.conf42.com/Rustlang_2024_Vishnu_Chilukoori_Srikanth_Gangarapu_empowering_fearless_programming), another overview of where Rust is used in production-style work, or [Suraj Modi (Uber) on exponential backoff](https://www.conf42.com/Rustlang_2024_Suraj_Modi_system_resilience_backoff_computing).

[Watch Andrey Makarov's talk](https://www.conf42.com/Rustlang_2024_Andrey_Makarov_wasm_assembly_code_web)

[Watch the talk on YouTube](https://youtu.be/ZX3MQnmgSds).

## Watch the talk

[Using Rust and WASM](https://www.conf42.com/Rustlang_2024_Andrey_Makarov_wasm_assembly_code_web) at Conf42 Rustlang 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

# Python to a deployed Wasm function in four Spin commands

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/python2024/python-to-wasm-in-four-spin-commands

In short: Sohan Maheshwar (Fermyon) at Conf42 Python 2024 on building serverless WebAssembly apps in Python with Spin, and why Wasm could fix cold starts

Sohan Maheshwar opens with a bold bet: the next wave of cloud computing will run on WebAssembly. At Conf42 Python 2024, the Developer Relations Lead at Fermyon backs it with a beginner-friendly explanation of how Wasm works, two live demos with Fermyon's open source framework Spin (a Python hello world deployed to the cloud in four commands, then a serverless Llama 2 call), and a look at the component model, which lets one app mix modules written in different languages.

It is an introductory talk on the speaker's company's tooling, aimed at people who have heard of neither Wasm nor serverless. If you already ship Spin apps, skip to the component model at the end.

## What is WebAssembly, minus the hype?

"The boring answer is it's just another bytecode format," as Sohan puts it. Wasm started in the browser, where Adobe, Figma and Shopify use it, as a portable compilation target. Think JVM, but for many languages: Rust, C++, JavaScript, TypeScript, Zig, Go and Python all compile to Wasm modules that run wherever a Wasm runtime does, on ARM or x86, Windows, Mac, Linux, a Raspberry Pi or Kubernetes.

Modules are sandboxed by default. His analogy: the module is a hotel guest, the runtime is the hotel; you get your room, shared facilities only if they are granted. WASI, the WebAssembly System Interface, is what made server-side Wasm practical, adding files, clocks and random numbers while keeping that sandbox and dropping any dependency on a browser or JavaScript.

## How does Python, an interpreted language, become Wasm?

Compiled languages like Rust go straight to a Wasm module. Interpreted ones need the interpreter itself compiled to Wasm: CPython in Wasm form gets bundled with your program. The good news is that you never touch that step. In the demo, the app manifest (`spin.toml`) simply calls `py2wasm` to build the module.

## What does the demo show?

`spin new` offers templates by trigger (HTTP, or Redis, since serverless is event driven) and language. He picks HTTP with Python, writes a handler that returns a 200 with a greeting, then `spin build`, `spin up` to test locally with curl, and a fourth command to deploy to Fermyon Cloud. The resulting `app.wasm` is a couple of megabytes.

The second demo calls Llama 2 through Spin's LLM interface in about ten lines of Python, with the model named in `spin.toml` so it can be swapped later. Running inference on a MacBook would take around ten minutes, so a plugin sends the local app's model calls to the cloud. The result is cat jokes. "Well, I didn't say the jokes are good, but well, it is a joke," Sohan Maheshwar said at Conf42 Python 2024.

## Why would Wasm change serverless?

His four reasons, with the figures he cites:

- **Binary size**: a Rust hello world is about 2 MB, about 300 KB compiled ahead of time; a basic Spin HTTP API is about 2.3 MB JIT and 1.1 MB AOT.
- **Startup time**: comparable to native code, around 2.3 times slower than native in the benchmark he cites.
- **Portability**: the same build runs across operating systems and architectures.
- **Security**: a capability-based model, where every inbound or outbound request and file access has to be granted.

The serverless argument is cold starts. He puts typical public cloud cold starts at around 500 milliseconds and up to two to three seconds on AWS Lambda, which teams work around by pinging functions to keep them warm and paying for the privilege. With Wasm, Fermyon cold starts a module on every execution in about two milliseconds and scales back to zero. The containers argument is utilisation: teams provision for the monthly peak, and lightweight Wasm apps scale fast and pack far more densely.

## What is the component model?

The part he is most excited about. If every language compiles to Wasm, and modules agree on interfaces, a JavaScript app can use a Rust YAML parser and a Python date formatter without caring what they are written in. For Python, componentize-py, from the Bytecode Alliance, turns an application into a component from a WIT file, the name of a WIT world, the Python module targeting it, and the directories holding its dependencies.

## Who should watch?

Python developers curious about Wasm on the server, and anyone tired of cold-start workarounds. Spin's docs live at developer.fermyon.com/spin.

## Related Conf42 talks

- Sohan Maheshwar on [the future of cloud with WebAssembly](https://www.conf42.com/Cloud_Native_2024_Sohan_Maheshwar_future_cloud_webassembly) at Conf42 Cloud Native 2024.
- Thorsten Hans on [serverless WebAssembly](https://www.conf42.com/Golang_2024_Thorsten_Hans_serverless_webassembly) at Conf42 Golang 2024.
- Deepu K Sasidharan on [containerless Kubernetes with WebAssembly](https://www.conf42.com/Rustlang_2024_Deepu_K_Sasidharan_kubernetes_containerless_webassembly) at Conf42 Rustlang 2024.

[Watch Sohan Maheshwar's talk](https://www.conf42.com/Python_2024_Sohan_Maheshwar_serverless_webassembly_app_spin)

[Watch the talk on YouTube](https://youtu.be/GIs01hFdzko).

## Watch the talk

[Build a Serverless WebAssembly App in Python using Spin](https://www.conf42.com/Python_2024_Sohan_Maheshwar_serverless_webassembly_app_spin) at Conf42 Python 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

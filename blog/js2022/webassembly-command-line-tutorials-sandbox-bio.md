# Real awk in the browser, and no server doing the work

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/js2022/webassembly-command-line-tutorials-sandbox-bio

In short: Robert Aboukhalil (Chan Zuckerberg Initiative) at Conf42 JavaScript 2022 on compiling C command-line tools to WebAssembly for sandbox.bio

The terminal in a sandbox.bio tutorial isn't a simulation. When you pipe `awk` into `head`, the real tools run, compiled from C to WebAssembly, inside your browser, with no server doing the computation. At Conf42 JavaScript 2022, [Robert Aboukhalil](https://www.conf42.com/JavaScript_2022_Robert_Aboukhalil_interactive_commandline_tutorials_webassembly), Senior Software Engineer at the Chan Zuckerberg Initiative, explained how he built it, and spent just as much time on when WebAssembly is the wrong tool.

Sandbox.bio hosts interactive command-line tutorials aimed mostly at bioinformaticians, with general ones on `awk` and `jq` too: instructions on the left, a live terminal on the right.

## What is WebAssembly, practically?

Aboukhalil's framing is refreshingly flat: it's another language the browser runs, next to HTML, CSS and JavaScript. Nobody writes it by hand. It's a compilation target, best supported today from C, C++ and Rust. He gives three reasons it has mattered: reusing existing desktop and command-line code without a rewrite, replacing slow JavaScript computation with faster code in some cases, and portability to any runtime, from Cloudflare and Fastly at the edge to Node and Deno.

## How do you get a C tool into the browser?

For C and C++ his pick is Emscripten. He walks through a bioinformatics tool written in C. Normally you'd build it with GCC; with Emscripten you swap in `emcc`, a wrapper around the compiler, and output a `.js` file instead of a binary, which gets you both the `.wasm` module and JavaScript glue that initialises it, calls functions and handles the file system.

The other flags barely change. Instead of linking zlib with `-lz`, you ask Emscripten for its port with `-s USE_ZLIB=1` and skip compiling zlib yourself; libpng and SDL work the same way. Since command-line tools expect files, Emscripten provides an in-memory virtual file system: you mount a user's local file onto it and hand the path to the tool as usual. Calling the tool becomes `Module.callMain()` with an array of arguments, and Emscripten converts those strings into what the module understands, because WebAssembly only deals in numbers. There are wrappers for the rest of the build too: `em++`, `emar`, `emmake`, `emcmake`, `emconfigure`.

He's honest that his example is the easy case. Threads, SIMD beyond 128 bits, inline assembly and sockets all make compiling harder, sometimes impractical.

## What does the app around it look like?

Xterm.js draws the terminal. Aboukhalil parses each command line into an abstract syntax tree to handle pipes, substitutions and variables, then walks it: call `awk`'s main with its arguments, feed the output into the `head` module. A background process saves the virtual file system's state to IndexedDB, so edits to a tutorial file survive a page refresh.

## Why not run the commands on a server?

Without WebAssembly, every command goes to a server that has to spin workers up and down to run arbitrary user input, and track every user's file state. With it, the server only serves static assets, which can sit behind a CDN. His list of wins: much cheaper, easy to scale to millions of users, safer because untrusted commands run inside the browser's sandbox, more responsive, and simpler state. The costs: tutorials use small subsets of large datasets, and every tool must compile to WebAssembly, which he calls the biggest drawback.

## When shouldn't you use it?

Three warnings. Too little computation (a Rust front-end UI compiled to WebAssembly adds complexity and overhead with no speed-up) or too much (two dozen CPUs and 50 GB of RAM) both miss the sweet spot of audio and video processing, games, simulations and playgrounds. Second, if someone already compiled the tool, use their library, such as sql.js or Pyodide. Third, don't try to swap your Nginx, Postgres and Flask containers for wasm binaries. "I think most people in the field agree that webassembly will not replace containers," Robert Aboukhalil said at Conf42 JavaScript 2022. Outside the browser, he sees it fitting two jobs: safely running user-provided code, and edge computing, where its fast start-up beats a container.

## Who should watch

JavaScript developers curious about WebAssembly who want a concrete Emscripten workflow and an honest list of limits. He covers the topic in depth in his book Level up with WebAssembly, and his open-source biowasm library has more examples of compiling complex tools.

## Related Conf42 talks

- [Using Rust and WASM](https://www.conf42.com/Rustlang_2024_Andrey_Makarov_wasm_assembly_code_web) by Andrey Makarov at Conf42 Rustlang 2024.
- [Go-ing Serverless with WebAssembly](https://www.conf42.com/Golang_2024_Thorsten_Hans_serverless_webassembly) by Thorsten Hans at Conf42 Golang 2024.
- [The Future of the Cloud is WebAssembly](https://www.conf42.com/Cloud_Native_2024_Sohan_Maheshwar_future_cloud_webassembly) by Sohan Maheshwar at Conf42 Cloud Native 2024.

[Watch the talk on YouTube](https://youtu.be/7mNesSk7p6A).

## Watch the talk

[Interactive command-line tutorials with WebAssembly](https://www.conf42.com/JavaScript_2022_Robert_Aboukhalil_interactive_commandline_tutorials_webassembly) at Conf42 JavaScript 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

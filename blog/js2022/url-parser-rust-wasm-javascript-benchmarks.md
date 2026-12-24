# He rebuilt Node's URL parser in Rust, then in JavaScript. C++ still won

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/js2022/url-parser-rust-wasm-javascript-benchmarks

In short: Yagiz Nizipli at Conf42 JavaScript 2022 on building a spec-compliant URL parser for Node.js in Rust/WebAssembly, then JavaScript, and what the benchmarks said

Every request your Node.js server handles goes through a URL parser, and in 2022 the one in Node was slow enough that its maintainers opened an issue about it. At Conf42 JavaScript 2022, [Yagiz Nizipli](https://www.conf42.com/JavaScript_2022_Yagiz_Nizipli_performant_url_parser), Node.js core collaborator and member of its performance team, told the story of trying to beat it twice: first in Rust compiled to WebAssembly, then in plain JavaScript. Both lost to the native C++ version, and the reasons are the useful part.

It's a rare honest benchmark talk. Nizipli doesn't hide the losing numbers, and the micro-optimisations he found along the way apply well beyond URLs.

## Why does a URL parser matter so much?

"URL parsers are the most important functionality for a web server," Yagiz Nizipli said at Conf42 JavaScript 2022. Walk through an OAuth flow and every arrow between user agent, client and authorisation server carries a URL that something has to parse. That makes the parser the baseline cost of every network request.

It's also the part nobody wants to touch, because it's complex and bug-prone. Nizipli found that an IPv4 address with more than four parts was handled differently in Node than in Chrome and Safari, and filed issues about Node's URL implementation not matching the specification. Those were later fixed.

## Isn't it just a regex?

No. The WHATWG URL specification defines a state machine with around 20 states: scheme start, no scheme, special authority, relative, file paths that behave differently on Windows and Unix, fragments. He reads a couple aloud, and the no-scheme state alone brings in opaque paths and base URLs. Special schemes imply default ports (80 for HTTP, 443 for HTTPS), so the parser has to know which is which.

## Why didn't Rust plus WebAssembly win?

The issue that started it, opened by James Snell of Node's technical steering committee, suggested a big speed-up from porting the parser to WebAssembly. The precedent looked good: undici, Node's HTTP client, compiled llhttp to WebAssembly and saw a 1,329% boost. Nizipli chose Rust, partly because it's fast and partly, he admits, because he wanted to learn it.

The catch is the boundary. WebAssembly talks to JavaScript through shared memory, so strings must be encoded from UTF-16 to UTF-8 and back, and Node's `TextEncoder` and `TextDecoder` are themselves implemented in C++. The whole point was to remove the C++ bridge, and the bridge came back through text encoding. In his rough benchmark, the Rust version was slower than native for the URL constructor and 86% slower for `URLSearchParams.set()`, because every getter and setter crosses the boundary.

## How fast can pure JavaScript get?

His second attempt became the url-state-machine npm package, a spec-compliant URL state machine in JavaScript. It came out about five to six times faster than the whatwg-url library, and still well behind Node's native implementation. The optimisations that got it there are the talk's best takeaways:

- **Functions over classes.** Up to Node 18, a class with private fields was 55% slower than the equivalent function and prototype.
- **Switch versus if.** With more than ten branches, `switch` was faster; with fewer, `if` won. Benchmark it, because V8 changes.
- **Numbers, not strings, for states.** Comparing strings means checking length and every character; switching states to numeric constants gave a large speed-up.
- **`slice` over `substring`**, which was faster for computing the fragment.
- **Check for `undefined`** instead of the spec's code point helpers, which means drifting from the spec's wording, with the risk of Unicode edge cases that are hard to track.
- **Memoise.** Set a special-scheme flag once when the scheme changes, instead of looking it up in an object every time.

## What were the final numbers?

Around 2,000 lines of code, more than 800 benchmarks, 99.9% spec compliance (the one failing test involves UTF-8 and UTF-16 encoding), and 733 web platform tests passing. Those tests covered only 96% of his code, which he argues is a gap in the web platform tests themselves. The work was his graduation thesis, and he thanks Matteo Collina and James Snell from Node.js.

His conclusion: until V8 improves for these operations, JavaScript can't match the native C++ parser.

## Who should watch

Node.js developers who care about hot-path performance, and anyone about to propose rewriting something in WebAssembly for speed without measuring the boundary cost first.

## Related Conf42 talks

- [Interactive command-line tutorials with WebAssembly](https://www.conf42.com/JavaScript_2022_Robert_Aboukhalil_interactive_commandline_tutorials_webassembly) by Robert Aboukhalil at Conf42 JavaScript 2022, where WebAssembly does pay off.
- [The Node.js Eventloop Fairytale](https://www.conf42.com/JavaScript_2023_Lorenzo_Pieri_nodejs_eventloop_fairytale) by Lorenzo Pieri at Conf42 JavaScript 2023.
- [Analyze the JS Heap and detect Memory Leaks](https://www.conf42.com/JavaScript_2023_Julian_Jandl_js_heap_memory_leaks) by Julian Jandl at Conf42 JavaScript 2023.

[Watch the talk on YouTube](https://youtu.be/k0zWsIYQUAA).

## Watch the talk

[Implementing a performant URL parser from scratch](https://www.conf42.com/JavaScript_2022_Yagiz_Nizipli_performant_url_parser) at Conf42 JavaScript 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

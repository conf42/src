# One request is enough to stall a Node.js app

Conf42 Blog, 2026-12-09. https://www.conf42.com/blog/js2024/one-request-can-stall-your-node-app

In short: Allon Mureinik (Black Duck) at Conf42 JavaScript 2024 on how JSON, XML bombs, ReDoS and sync I/O let a single request block the Node.js event loop

You don't need a botnet to take a Node.js service down. A 36-character query string can do it. At Conf42 JavaScript 2024, Allon Mureinik, Senior Engineering Manager at Black Duck, walked through four everyday patterns (JSON parsing, XML and YAML entity expansion, backtracking regexes and synchronous storage calls) that let one request tie up the event loop, and the cheap fixes for each.

He is explicit about scope: no DDoS, no rate limiters, no load balancers. Those belong to the deployment layer. This talk is about what the application itself can do so that a single malicious request can't deny service to everyone else.

## Why is Node.js so exposed to this?

Because of the same design that makes it fast. Node runs user requests on a single main thread, the event loop, and hands slow work (usually I/O) to a small worker pool. That works as long as every tick on the loop is tiny. Anything that hogs the loop blocks every other request in the queue.

That reframes the problem. "If a malicious request takes two hours to fulfill, that might be okay," Allon Mureinik said at Conf42 JavaScript 2024. What matters is whether legitimate users get served during those two hours. DoS defence here is about not blocking others, not raw speed.

## JSON: linear, boring, still worth a limit

`express.json()` ends up calling `JSON.parse` on the event loop, and his benchmark shows parse time growing roughly linearly with body size. An attacker gets a linear lever, which is the least scary case, but it is also the easiest to close. His real-world example: a customer login form with 8-character usernames and 12-character passwords whose backend happily parsed a 2 MB JSON body. The fix is one option, `express.json({limit: '40kb'})`, or whatever your real payloads need plus a buffer. Where big JSON is part of the protocol, parse it off the loop with a streaming library such as JSONStream or BFJ. BFJ is slower than `JSON.parse` by its own documentation, and that's fine: slow in a worker beats fast on the loop.

## XML and YAML: a billion laughs in 650 bytes

The classic billion laughs attack nests entity definitions ten deep, each expanding to ten of the previous one. His graph is the punchline: at seven levels the XML is about 650 bytes and expands to roughly 29 MB in memory; eight levels heads towards a gigabyte.

The defences come in order of preference: don't use XML, don't let tainted input reach your XML parser, and if you must parse it, switch entity expansion off (for the libxml wrappers, `noent: false` or `huge: false`). In 24 years as an engineer and manager he recalls one system that genuinely needed on-the-fly entity definitions. Then sanitise before parsing, not after. And for anyone feeling smug about never touching XML: YAML supports the same recursive references, so YAML bombs exist too, and the same tactics apply.

## ReDoS: 35 characters, five minutes

The regex demo uses the deliberately silly pattern `/(a+)+/` against strings of a's followed by a single b, forcing the engine to backtrack through every grouping. Up to about 30 characters it stays bearable. Then it falls off a cliff: around 35 a's took about 300,000 ms, roughly five minutes, and at 36 the benchmark ate enough CPU that the music he was playing started lagging and he killed it.

The mitigations:

- Check hard-coded regexes for nested quantifiers; SAST tools are good at this.
- Don't accept raw regexes from users. If you need wildcard search, accept a simplified syntax and build the regex server-side.
- Put length limits on any tainted input that a risky regex evaluates.
- Use [RE2](https://github.com/google/re2), which has no backtracking and so isn't vulnerable to ReDoS, or a vetted library such as validator.js instead of hand-rolled patterns for emails and URLs.

## Sync storage calls are the wrong way, full stop

`fs.readFileSync` and every other `*Sync` API, in core or in fs-extra or adm-zip, tells you it will do its work on the event loop. Fine at startup, never inside a request handler. Your laptop's NVMe hides the cost; the cloud provider's storage, which you don't control, won't. His summary of the two options: there's the async way, and there's the wrong way.

## Who should watch

Node.js backend developers who think about SQL injection and XSS but have never benchmarked their parsers. His closing argument is that DoS bugs take far less skill to exploit than injection: nothing gets stolen, but the business stops. Review the defaults of every library you ship, because they are rarely tuned for production, let alone security.

## Related Conf42 talks

- Lorenzo Pieri on [the Node.js event loop](https://www.conf42.com/JavaScript_2023_Lorenzo_Pieri_nodejs_eventloop_fairytale) at Conf42 JavaScript 2023.
- Muhammad Yasir Rafique on [taming memory leaks in Node.js](https://www.conf42.com/JavaScript_2024_Muhammad_Yasir_Rafique_42_memoryleaks_nodejs_diagnostics) at Conf42 JavaScript 2024.
- Rizel Scarlett on [JSON Web Tokens and mobile security](https://www.conf42.com/JavaScript_2024_Rizel_Scarlett_56_jsonwebtokens_mobile_security) at Conf42 JavaScript 2024.

[Watch Allon Mureinik's talk](https://www.conf42.com/JavaScript_2024_Allon_Mureinik_4_dosattacks_nodejs_prevention)

[Watch the talk on YouTube](https://youtu.be/ICwdGUjpV-o).

## Watch the talk

[This DoS goes loop-di-loop - preventing DoS attacks in your Node.js application](https://www.conf42.com/JavaScript_2024_Allon_Mureinik_4_dosattacks_nodejs_prevention) at Conf42 JavaScript 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

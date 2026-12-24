# Node.js stack traces can carry local variables, via the inspector

Conf42 Blog, 2026-12-09. https://www.conf42.com/blog/js2024/nodejs-inspector-local-variables-stacktraces

In short: Abhijeet Prasad (sentry.io) at Conf42 JavaScript 2024 on attaching local variables to Node.js production stack traces with the inspector API

A production stack trace tells you which line threw. It doesn't tell you what `userId` was at the time, and that is usually the question. At Conf42 JavaScript 2024, Abhijeet Prasad, a software engineer who maintains Sentry's open source JavaScript SDKs, showed how the team made local variables appear next to Node.js stack frames by turning the built-in `inspector` module, the same machinery debuggers use, into a production tool.

It is a short talk about how Sentry built the feature, so the product is front and centre, but the technique and the list of things that went wrong apply to anyone curious about the Node.js inspector.

## Why couldn't Node.js do this before?

Sentry already attached local variables to stack frames for Python, PHP and Ruby, where the language exposes the data. JavaScript doesn't: no standard library API hands you the variables in scope when an error is thrown, and the feature request stayed open for a long time because the answer was always that the runtime couldn't do it. Then the team realised the `node:inspector` module, built on the V8 inspector protocol, could. A debugger attached to a process can see every frame's scope, so a debugger you attach to yourself can too.

## How does it work?

The SDK opens an inspector session and starts a worker thread whose job is to watch it. The worker tells the debugger to pause on exceptions, caught or uncaught. When an error is thrown in the main thread:

1. The debugger pauses the main process.
2. The worker checks the pause reason is a real exception, then walks every frame of the stack, not just the top one.
3. For each frame it collects the local variables through `Runtime.getProperties`, flattening objects and arrays into something serialisable.
4. It calls a function in the paused process that writes the frames and their variables to a global, releases the inspector objects to avoid leaking memory, and resumes.

When the SDK turns the error into an event, it looks up that global and attaches the variables to the matching frames. "although it can be weird, you're actually pausing the process, it's actually not that expensive to do this," Abhijeet Prasad said at Conf42 JavaScript 2024.

For users, all of this sits behind one option in the SDK's init call, `includeLocalVariables: true`. His demo is an Express app that throws with a few variables in scope, which then show up in the event beside each frame.

## What went wrong along the way?

The challenges list is the most useful part for anyone thinking of doing this themselves:

- **Worker overhead and memory pressure.** A worker and an inspector session per process have a CPU and memory cost that needed keeping in check.
- **Handled versus unhandled exceptions.** Pausing behaves differently for an error you catch than for one that bubbles up to the global handlers.
- **ESM versus CommonJS.** At the time of the talk, a Node.js bug kept the feature from working fully under ESM (tracked in [nodejs/node#38439](https://github.com/nodejs/node/issues/38439)).
- **Minified code.** Variables renamed by a TypeScript-plus-minifier build, say for a Lambda deploy, can't be mapped back yet; that waits on the source map spec adding support for minified variable names.
- **One inspector at a time.** With local variables on, you can't attach your own debugger to the same process.
- **Node.js only.** It relies on the V8 inspector and Node's standard library, so browsers, Bun and Deno are out for now.

The implementation, edge cases included, is in the open source [sentry-javascript](https://github.com/getsentry/sentry-javascript) repository.

## Who should watch?

Node.js developers who debug production errors from stack traces alone, and anyone who wants to see the inspector module used for something other than breakpoints. It is brief and concrete.

## Related Conf42 talks

- Finbar Fleming on [debugging errors in production](https://www.conf42.com/JavaScript_2022_Finbar_Fleming_debugging_errors_in_production) at Conf42 JavaScript 2022.
- Muhammad Yasir Rafique on [diagnosing memory leaks in Node.js](https://www.conf42.com/JavaScript_2024_Muhammad_Yasir_Rafique_42_memoryleaks_nodejs_diagnostics) at Conf42 JavaScript 2024.
- Gabriel Schulhof on [cutting memory in a GraphQL subscription server](https://www.conf42.com/JavaScript_2024_Gabriel_Schulhof_25_travails_memory_inmemory) at Conf42 JavaScript 2024.

[Watch Abhijeet Prasad's talk](https://www.conf42.com/JavaScript_2024_Abhijeet_Prasad_1_superchargedproduction_stacktraces_localvariables)

[Watch the talk on YouTube](https://youtu.be/sA1wPo-GTzU).

## Watch the talk

[Supercharged production stacktraces with local variables](https://www.conf42.com/JavaScript_2024_Abhijeet_Prasad_1_superchargedproduction_stacktraces_localvariables) at Conf42 JavaScript 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

# A promise won't save your frozen UI, a Web Worker will

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/js2021/web-workers-keep-the-ui-thread-free

In short: Atila Fassina (SAP) at Conf42 JavaScript 2021 on concurrency vs parallelism in JavaScript and moving heavy work into Web Workers, with Comlink for types

Wrapping a huge computation in a promise does not stop it freezing your UI; it just freezes it slightly later. Atila Fassina, Lead Frontend Engineer at SAP, shows exactly that in his Conf42 JavaScript 2021 talk, [Multi-Thread demystified](https://www.conf42.com/JavaScript_2021_Atila_Fassina_MultiThread_demystified), then moves the same task into a Web Worker in about ten lines of React and TypeScript. His point: leaving the main thread is cheap, and more frontend developers should keep it in their toolbox.

## Concurrent is not parallel

He starts by separating the two ideas. Concurrent threads are like chat threads: you can switch between them fast enough that nobody notices, but you never reply to two at once; they compete for one engine. Parallel threads are a one-person band playing accordion, keyboard and trumpet at the same time.

setTimeout, setInterval and promises are all concurrent. A setTimeout callback arrives late if a long task is running, setInterval stays on schedule at the expense of everything else on the main thread, and promises are more efficient but behave the same way in nature. For real parallelism in the browser, the main tool is Web Workers, and they are what UX loves: nothing running in a worker blocks interaction with the page.

## What changes inside a worker

The rules he lists are the ones that bite in practice:

- **Different global scope.** No window; a DedicatedWorkerGlobalScope or SharedWorkerGlobalScope instead, reachable as self for isomorphic code. Shared workers are, as far as he knows, gone from WebKit, so not an option in Safari.
- **Data is copied, not shared.** Messages go through postMessage and the structured clone algorithm, so the main thread and the worker hold perfect copies, never the same instance. Wait for the result before touching the data again.
- **Errors are silent unless you listen.** A runtime error in the worker does not block the main thread, which also means nobody hears it fail unless you handle the error event.
- **No DOM.** Only thread-safe APIs are available, which is fine, because UI work belongs on the main thread.
- **CSP is not inherited.** In nearly every case the worker does not inherit the page's Content Security Policy, so set the right headers on the worker script request, or it runs as if there were none. The exceptions he names are workers from UUID origins and inline workers embedded in the page.

## The demo: three ways to run one big task

A stopwatch keeps the recording honest. Run the task synchronously and the UI freezes; every click on the button lands at once when it finishes. Run it in a promise and nothing improves, because the task is too big to interleave. Run it in a Web Worker and the UI stays responsive with a loading state while the work happens in the background.

The plain version is short: the worker listens for the message event and posts back the result; the React component creates the worker from a URL its bundler understands (Parcel 2 in his case, webpack works too), posts the task size and sets state when the message returns. No dependencies.

What bothered him was postMessage accepting anything. Comlink fixes that by wrapping the worker in a Proxy-based remote procedure call: expose an object with your task in the worker, export its type, then wrap the worker in the main thread with that type as a generic. Calls become strongly typed promises, and the click handler just becomes async. Comlink needs Proxy support, so Internet Explorer 11 is out without a polyfill.

## There is more under the hood

importScripts loads third-party code into a worker (handle the network error, or it surfaces as a runtime error that stops the thread), workers can spawn subworkers, and service workers and audio worklets also run off the main thread. Fassina said at Conf42 JavaScript 2021: "I just want to make it very clear that getting out of the main thread is very doable and cheap". He is not arguing for heavy computation on the client, only for using a worker when you do need it.

## Who should watch

Frontend developers with one expensive operation that makes the page stutter (parsing, sorting, number crunching), and React developers who have never created a worker. The concurrency analogies make it a good first talk on the topic.

## Related Conf42 talks

- Majid Hajian's [Let the main thread breathe!](https://www.conf42.com/JavaScript_2020_Majid_Hajian_main_thread) at Conf42 JavaScript 2020.
- Tamas Piros on [speeding up JavaScript with WebAssembly](https://www.conf42.com/JavaScript_2021_Tamas_Piros_Supercharge_Web_Assembly), from the same event.
- Lorenzo Pieri's [Node.js event loop fairytale](https://www.conf42.com/JavaScript_2023_Lorenzo_Pieri_nodejs_eventloop_fairytale) at Conf42 JavaScript 2023.

[Watch Atila Fassina's talk](https://www.conf42.com/JavaScript_2021_Atila_Fassina_MultiThread_demystified)

[Watch the talk on YouTube](https://youtu.be/WeD_9LnsMyg).

## Watch the talk

[Multi-Thread demystified](https://www.conf42.com/JavaScript_2021_Atila_Fassina_MultiThread_demystified) at Conf42 JavaScript 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

# Move work off the main thread for reliability, not speed

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/js2020/main-thread-workers-wasm-worklets

In short: Majid Hajian at Conf42 JavaScript 2020 on freeing the main thread with web workers and Comlink, AssemblyScript and CSS Paint worklets

At 60 frames per second the browser gives you about 16.6 milliseconds per frame, at 90 about 11, at 120 about 8, and that budget is the same on an iPhone and a Nokia 2.1. At Conf42 JavaScript 2020, [Majid Hajian](https://www.conf42.com/JavaScript_2020_Majid_Hajian_main_thread), a software engineer based in Oslo, PWA book author and conference organiser, walked through three ways to keep heavy work off the main thread: web workers made pleasant with Comlink, WebAssembly written in AssemblyScript, and worklets. His central point is that moving work to another thread may not make it faster. It makes the app predictable.

## Why the main thread is out of breath

He starts with who's on the web: by his numbers, connected users went from around 50% of the world's population in 2018-19 to around 60% in 2020, many of them on phones that look smart but have weak hardware. Meanwhile the main thread handles events, JavaScript execution, style, layout, paint and compositing, and we keep adding APIs and work to it while expecting smooth scrolling and no janky frames. The same task can fit the frame budget on one phone and blow through it on another. That unpredictability is the enemy.

## Web workers, without the postMessage pain

Workers have been stable across browsers since around 2012. Each is like a headless tab: its own event loop, isolated memory, no DOM, and on a multi-core device they can genuinely run in parallel. What stops people using them is `postMessage`. Comlink, from Google's developer team, wraps the worker in a proxy so you call exposed worker functions from the main thread and `await` the result like any promise. His React example moves a slow synchronous sort into a worker and sets state when it returns (and terminates the worker when done).

How do you decide what moves? Ask whether the task needs the UI. If not, treat the main thread as the UI thread and run business logic elsewhere. His bigger example: keep the view and action dispatch in the main thread and move the Redux store and reducers into a worker, since reducers are synchronous and can block.

Then the honest bit about speed. Spinning up a worker and passing data has overhead, so a single task may not be faster. "The question is that how more reliable is your application?" Majid Hajian said at Conf42 JavaScript 2020. Parallelism across cores can make it faster, but that is hard to measure and outside a web developer's control. His demo makes the case visually: sorting on the main thread freezes an animation; the same sort in a worker leaves it smooth.

## WebAssembly, if you'd rather not write C++ or Rust

AssemblyScript compiles a strict subset of TypeScript to Wasm. You install it from npm, scaffold a project, and write ordinary TypeScript using WebAssembly's numeric types. The AssemblyScript loader's `instantiateStreaming` takes care of the usually fiddly part of loading the module and getting at its exports. His larger example encodes camera video to MP4 entirely in the browser without blocking the UI.

He warns against assuming Wasm is simply fast: measure. Its real advantage is that it starts on a predictable performance path and stays there, while JavaScript may start slow and speed up only as the engine optimises it.

## Worklets: off-thread access to rendering

Worklets give low-level access to the rendering pipeline from a separate thread, in paint, animation, layout and audio flavours. Most are still new and patchily supported, so he focuses on the CSS Paint API from Houdini, which had the widest support. You register a paint class in a JavaScript module, feature-detect support (important for progressive web apps), add the module to `CSS.paintWorklet`, and use `paint()` in CSS. His demos draw a checkerboard background and generate barcodes on the fly while an animation keeps running.

## Who should watch

Front-end developers whose apps stutter on mid-range Android phones, and React developers wondering whether workers are worth the hassle. The talk is a broad tour with short demos rather than a benchmark study, and his own conclusion is that each tool needs measuring in your app.

## Related Conf42 talks

- Atila Fassina on [multi-threading in JavaScript, demystified](https://www.conf42.com/JavaScript_2021_Atila_Fassina_MultiThread_demystified).
- Kevin Uehara on [web workers for heavy processing](https://www.conf42.com/DevOps_2024_Kevin_Uehara_webworkers_heavy_processing).
- Kevin Scott on [image super-resolution in the browser](https://www.conf42.com/JavaScript_2020_Kevin_Scott_image_super_resolution), where UI blocking was the main obstacle, at the same event.

[Watch Majid Hajian's talk](https://www.conf42.com/JavaScript_2020_Majid_Hajian_main_thread)

[Watch the talk on YouTube](https://youtu.be/n7EHNRfYj0U).

## Watch the talk

[Let the main thread breathe!](https://www.conf42.com/JavaScript_2020_Majid_Hajian_main_thread) at Conf42 JavaScript 2020.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

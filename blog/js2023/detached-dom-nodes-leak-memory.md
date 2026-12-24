# The stair-step chart that means your components never die

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/js2023/detached-dom-nodes-leak-memory

In short: Julian Jandl (Push-Based.io) at Conf42 JavaScript 2023 on reading the JS heap, GPU layer memory, and hunting detached DOM nodes with browser dev tools

"Aw, Snap!" is usually not a bug in Chrome. It is the browser killing a tab that ate too much memory, and leaks are a common reason it got there. At Conf42 JavaScript 2023, Julian Jandl, performance engineer at Push-Based.io, explains what actually fills a tab's memory, how to read a heap snapshot, and a repeatable routine for finding leaks, ending with Microsoft Edge's Detached Elements tool pointing straight at the leaking line of code.

## What eats memory in a browser tab?

Three things, in his breakdown. Your JavaScript objects: `let movie = { title: 'Spiderman' }` lives in memory until it is nulled, and a spread copy for immutability doubles the cost. The DOM your templates produce: every node and its attributes and text take space. And composition layers from your CSS, which live in GPU memory, a resource low-end phones don't have much of.

## Reading the heap without drowning

For a quick look, Chrome's Performance Monitor charts JS heap size, DOM node count and event listeners over time, and the Task Manager (and, in newer Chrome, a tooltip on the tab itself) shows the footprint. For depth, there is the Memory tab and three terms worth learning. Shallow size is the object alone. Retained size is everything freed if the object goes, and it is the number to prioritise by. Distance is how far the garbage collector has to walk the graph to reach the node.

The routine: hit the collect-garbage icon first, then take a heap snapshot, then filter by class name. His `FindMe` demo object with a large array shows up in a 5 MB snapshot for a page with one title on it. Select a node and the retainers list shows who is still holding on to it, which is the thread you pull when hunting leaks.

## Layers cost real megabytes

`will-change: transform`, `translateZ(0)`, 3D transforms, `<video>`, `<canvas>`, animated opacity or transform and a few stacking situations each promote an element to its own layer. Chrome's Layers panel (hidden under More tools) shows them in a rotatable 3D view, with a memory estimate and the compositing reason for each. On the Observable landing page, one tile with an accelerated transform animation costs 10.5 MB; the outer document layer, 35 MB. Fine on a desktop GPU, less fine on a phone.

## What leaks, and how do you spot it?

A leak is memory your app allocated and no longer uses but can't release. Julian Jandl said at Conf42 JavaScript 2023: "So the worst case is when you repeatedly allocate memory without cleaning up." Mount and unmount a leaky component a few times and the Performance Monitor draws a staircase. His example run added 50 MB of heap, 70,000 DOM nodes and 400 event listeners. A healthy app climbs a little and drops back after garbage collection.

The usual culprits:

- **`console.log`**: the console keeps a reference to whatever you logged, even when DevTools is closed.
- **Globals**: anything on `window`, or a module-level const outside the component's class scope, never goes away.
- **Leftover subscriptions**: intervals, RxJS timers and event listeners that are never torn down keep their closures, and everything those reference, alive. He calls this the number one cause.
- **DOM references**: remove a button while a function still references it, and it becomes a detached element, gone from the page but not from memory.

## Edge's Detached Elements tool does the tracing

Since front-end code is mostly components tied to DOM nodes, detached elements are where leaks show up. Edge 93 added a Detached Elements tool. His order of operations (the buttons sit in the wrong order, he notes): collect garbage, read detached elements, then analyse the heap. Entries without an ID afterwards can be ignored. Clicking one opens the retainers list, where a `V8EventListener` entry links to the source line.

In the demo, toggling a list pushes the heap from 120 MB to 200 MB to 270 MB, and forced garbage collection doesn't help. The trail ends at an anonymous `change` listener on a bold toggle inside a plain JavaScript `ListItem` class. The fix is the one every framework does for you: store the handler as a named property, add a `destroy()` method that calls `removeEventListener` with it, and call it when the list is torn down. After that, a manual garbage collection takes the heap back to about 7 MB.

## Who should watch

Front-end developers with a single-page app that gets slower the longer it stays open, and anyone who has never opened the Memory tab on purpose. It is a practical tools tour; you can follow along with your own app.

## Related Conf42 talks

- Muhammad Yasir Rafique on [taming memory leaks in Node.js](https://www.conf42.com/JavaScript_2024_Muhammad_Yasir_Rafique_42_memoryleaks_nodejs_diagnostics) at Conf42 JavaScript 2024.
- Gabriel Schulhof's [In Memory Of Travails](https://www.conf42.com/JavaScript_2024_Gabriel_Schulhof_25_travails_memory_inmemory) at Conf42 JavaScript 2024.
- Assaf Krintza on [React performance](https://www.conf42.com/JavaScript_2021_Assaf_Krintza_React_Performance) at Conf42 JavaScript 2021.

[Watch Julian Jandl's talk](https://www.conf42.com/JavaScript_2023_Julian_Jandl_js_heap_memory_leaks)

[Watch the talk on YouTube](https://youtu.be/8c7c9_aa8fY).

## Watch the talk

[Analyze the JS Heap and detect Memory Leaks](https://www.conf42.com/JavaScript_2023_Julian_Jandl_js_heap_memory_leaks) at Conf42 JavaScript 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

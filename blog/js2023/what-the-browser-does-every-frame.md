# Your browser has about ten milliseconds per frame. Stop wasting them

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/js2023/what-the-browser-does-every-frame

In short: Francesco Sciuti (devmy) at Conf42 JavaScript 2023 on browser processes, the critical rendering path and how to keep frames inside budget

Every janky animation you've ever closed in disgust was a browser that missed its deadline. At Conf42 JavaScript 2023, Francesco Sciuti, CEO of the Italian frontend consultancy devmy and a Google Developer Expert and Microsoft MVP, took a half-hour tour inside the browser: the processes it runs, the journey from bytes to pixels, and why each frame is a race against the clock that your code can help or sabotage.

It is a conceptual talk with diagrams rather than code, delivered with Sicilian hand gestures and Batman references. If the phrase critical rendering path makes you nod vaguely, this is your refresher.

## Why should a web developer care how browsers work?

Browsers, he points out, are the most widely used software there is, ready to run any kind of application, built from millions of lines of C++. You don't have to write one, but understanding some of its mechanics explains why things that seem absurd happen, and lets you make better decisions. His framing for the topic: users love to see pixels as quickly as possible, and browser makers have to deliver that against whatever you shipped.

## One browser, many processes

There is no standard for browser architecture, but the common design today is multi-process, and the talk follows Chromium's:

- **Browser process**: the UI (address bar, tabs, menus), coordination of the other processes, and creation and teardown of renderers.
- **Renderer processes**: roughly one per tab (iframes can get their own), parsing HTML, running JavaScript and owning the DOM.
- **Network process**: every request, isolated so a crash or a security issue doesn't take down everything.
- **GPU process**: hardware acceleration, working closely with the renderers.

They talk over IPC. The upside is sandboxing, hang detection for a runaway tab, privacy of sensitive data and site isolation; the downside is extra memory and a lot of chatter between processes. Typing a URL is a relay race: the browser process hands the request to the network process, then commits the response to a renderer, which takes over the navigation.

## What happens between bytes and pixels?

Inside the renderer the pipeline runs parsing, style, layout, paint and compositing:

- **Parsing**: raw bytes become characters, then tokens (an opening `div` tag becomes a start token), then DOM nodes. CSS goes through a similar process into the CSSOM.
- **Layout**: the main thread walks the DOM and styles to build the layout tree, with only visible elements, then computes the exact size and position of every one of them. This is reflow, and it is expensive.
- **Paint**: the browser works out z-order and turns the layout into paint records: what to draw, in what order, what overlaps.
- **Compositing**: the page is split into layers; the compositor thread, separate from the main thread, breaks them into tiles for the raster threads, assembles a compositor frame and sends it via the browser process to the GPU. Scrolling can be handled here without the main thread.

Input follows the same split. The browser process only knows where a touch happened, and passes it to the renderer. The compositor tracks the regions with event listeners attached, the non-fast-scrollable regions, and only waits for the main thread when input lands in one of them. Elsewhere it keeps producing frames.

## How tight is the frame budget?

"It's crucial for the browser to render about 60 frames per second to ensure smooth animation," Francesco Sciuti said at Conf42 JavaScript 2023. By his estimate that leaves the pipeline roughly ten milliseconds per frame, and missing it is what users see as jank.

The good news is that not every frame needs every step. Change only a text colour and layout can be skipped. Animate with `transform` and `opacity` and the browser can skip layout and paint, leaving the work to the compositor and GPU. And the event loop lives on the main thread, alternating between your tasks and the render steps, so a long task directly delays the next frame.

## So how do you make the browser's life easier?

His closing list of things to dig into:

- `requestAnimationFrame` for visual updates and `requestIdleCallback` for work that can wait.
- `will-change` to promote an element to its own layer, used with care.
- `async` and `defer` on scripts.
- Web Workers to move heavy work off the main thread entirely.
- `preload` to manage resource priority.
- Learning which CSS properties and JavaScript APIs force layout and paint, and avoiding them in hot paths.

## Who should watch

Frontend developers who know the event loop from interview prep but have never connected it to rendering, and anyone debugging scroll jank who wants the mental model before opening the Performance panel. Browser engineers can skip it, and he asks the Chrome team to be merciful anyway.

## Related Conf42 talks

- Francesco Leardini on [browser web APIs](https://www.conf42.com/JavaScript_2021_Francesco_Leardini_browser_web_APIs) at Conf42 JavaScript 2021.
- Assaf Krintza on [React performance](https://www.conf42.com/JavaScript_2021_Assaf_Krintza_React_Performance) at Conf42 JavaScript 2021.
- Kilian Valkhof on [moving features from JavaScript to CSS and HTML](https://www.conf42.com/JavaScript_2023_Kilian_Valkhof_moving_features_css_html) at the same event.

[Watch Francesco Sciuti's talk](https://www.conf42.com/JavaScript_2023_Francesco_Sciuti_browsers_made_by_others)

[Watch the talk on YouTube](https://youtu.be/IOBWv_pavRE).

## Watch the talk

[We are all good with browsers made by others](https://www.conf42.com/JavaScript_2023_Francesco_Sciuti_browsers_made_by_others) at Conf42 JavaScript 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

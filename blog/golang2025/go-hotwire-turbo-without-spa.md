# Go plus Hotwire Turbo gives you SPA-style updates with no JavaScript

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/golang2025/go-hotwire-turbo-without-spa

In short: Chidambaram Ganapathy Sundaram and Utsav Gupta of Infosys at Conf42 Golang 2025 demo Turbo Frames and Turbo Streams on a Go backend, chatbot included.

Most side projects do not need a single-page application, yet most of them get one anyway. At Conf42 Golang 2025, Chidambaram Ganapathy Sundaram and Utsav Gupta, senior technologists at Infosys and co-leads of its internal Go guild, showed how a Go backend plus Hotwire's Turbo library gives partial page updates and live streaming responses without writing any JavaScript.

This is a hands-on talk: a short history lesson, a clear explanation of Turbo, then a live demo built on Go templates and a pair of HTTP handlers. Go web developers can follow along line by line.

## Do we even need a frontend framework?

The setup is relatable. Their guild builds accelerators, side projects that can later be reused in client work, with volunteers who have limited time. The backend choice was easy: Go, a Postgres instance they already had, a VM to host it. The frontend stalled on framework choice, until they asked whether they needed one at all, as long as the result did not look like it came from the nineties.

Their history of the web makes the point: server-rendered HTML in the nineties, Ajax in the 2000s, SPAs in the 2010s to cope with scale. Today SPAs are treated as the default, sometimes the only, option, whether or not an application needs what they bring.

## ROCA and Hotwire

The way out came from the ROCA style guide, Resource-Oriented Client Architecture, a set of recommendations built on REST, progressive enhancement and unobtrusive JavaScript, with the server returning semantic HTML. Hotwire, short for HTML over the wire, fits those recommendations. It comes from the Rails ecosystem, runs in production at Basecamp and HEY, and has three parts: Turbo for updating page segments, Stimulus for attaching small bits of JavaScript to HTML, and Native for running Hotwire apps on Android and iOS.

## The demo: frames, then streams

The first demo is a greeting form served by two Go handlers, an index handler and a POST greet handler, with a synthetic 100 ms delay to feel realistic. Without Turbo, each submit reloads the whole page. With Turbo, the steps are small: include the Turbo script in the header layout, wrap the target area in a `turbo-frame` with an id, and move the greeting view into a partial that the handler renders as its response. The network tab now shows a fetch request, and Turbo swaps just that frame.

The second demo is a chatbot. A thin Go wrapper around an HTTP client calls Google's Gemini API, and messages are stored in memory as structs with a sender and text. To append replies instead of replacing the page, they switch to Turbo Streams: the handler returns a `turbo-stream` element with an append action targeting the messages container, with the content wrapped in a `template` tag.

The gotcha worth the price of admission: Turbo Streams only work if the response content type is `text/vnd.turbo-stream.html`. Leave it at `text/html`, as the earlier demos did, and the stream simply does not work. Turbo Streams also support WebSockets and server-sent events, and their Gocha Turbo repository shows a WebSocket version of the chatbot.

## What it bought them

Their report on the project is modest and concrete: one repository and one pipeline for the whole application, an effort about half of their original estimate for an SPA, and developers happy to work with a small set of tools.

## Who should watch

Go developers who write backends and dread the frontend, teams building internal tools or prototypes, and anyone weighing whether an SPA is earning its complexity. If your app genuinely needs rich client-side state, this will not replace React for you, but it may shrink the parts that use it.

## Related talks

- [Nikolay Pryanishnikov on Hono, a multi-runtime web framework](https://www.conf42.com/Cloud_Native_2024_Nikolay_Pryanishnikov_hono_multiruntime_framework) at Conf42 Cloud Native 2024.
- [Michael Solati on building progressive web apps](https://www.conf42.com/JavaScript_2020_Michael_Solati_progressive_web_app) at Conf42 JavaScript 2020.

[Watch Chidambaram Ganapathy Sundaram and Utsav Gupta's talk](https://www.conf42.com/Golang_2025_Chidambaram_Ganapathy_Sundaram_Utsav_Gupta_fullstack_development_hotwire), part of [Conf42 Golang 2025](https://www.conf42.com/golang2025).

[Watch the talk on YouTube](https://youtu.be/RfBrwC5b0yE).

## Watch the talk

[Turbocharged Golang: Revolutionizing Full Stack Development with Hotwire](https://www.conf42.com/Golang_2025_Chidambaram_Ganapathy_Sundaram_Utsav_Gupta_fullstack_development_hotwire) at Conf42 Golang 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

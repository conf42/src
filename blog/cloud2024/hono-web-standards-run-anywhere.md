# Write the handler once, move it from Lambda to Workers with Hono

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/cloud2024/hono-web-standards-run-anywhere

In short: Nikolay Pryanishnikov (Station Labs) at Conf42 Cloud Native 2024 on Hono, a TypeScript web framework built on web standard APIs that runs on any JS runtime

Moving an API from AWS Lambda to Cloudflare Workers, or from Node.js to Deno, usually means rewriting every handler, because each runtime invented its own request and response shapes. At Conf42 Cloud Native 2024, Nikolay Pryanishnikov, Full Stack TypeScript Developer at Station Labs, shows why that is changing: runtimes are converging on the `Request` and `Response` objects from `fetch`, and Hono, a small web framework built only on those web standard APIs, runs the same code on Node.js, Deno, Bun, Cloudflare Workers, Fastly Compute, Vercel, Netlify, Lambda and Lambda@Edge.

The talk is in two halves: why JavaScript runtimes disagree, then a tour of Hono's features, with code for each.

## Why does the same handler not run everywhere?

He starts with the distinction people blur: an engine executes code (V8 in Chrome, Node.js and Deno; JavaScriptCore in Safari and Bun; SpiderMonkey in Firefox), while a runtime adds the event loop, libraries and APIs around it. Runtimes disagree on all of the latter. Reading a file is `readFile` from `fs/promises` with an encoding in Node.js and `Deno.readTextFile` in Deno. A Lambda handler receives `event` and `context` and returns a value; a Vercel Node.js handler receives `req` and `res` and calls `res.send`.

Worse, one provider can mean two runtimes. Vercel's Node.js and Edge runtimes need different code, and the Edge one accepts only ESM packages, not CommonJS. Serverless runtimes in general may limit npm packages, expose only web standard APIs, or block direct database connections.

The way out is WinterCG, a community group of Cloudflare, Vercel, Deno, Node.js and others working on runtime interoperability through shared web standard APIs. With `fetch`'s `Request` and `Response`, a handler takes a request and returns a new response, and the code moves.

## The forgotten return

His argument for the new API shape comes from production pain. With the `res.status(); res.send()` style, forget the `return` and execution carries on, sometimes writing a second response, and you find out from errors in production. Returning a `Response` makes that bug impossible. "If you are returning, you must return something," Nikolay Pryanishnikov said at Conf42 Cloud Native 2024, and once you return, execution stops.

## What Hono gives you on top

Hono, Japanese for flame, was created by Yusuke Wada, a developer advocate at Cloudflare. Nikolay's tour of it:

- **Portability.** Server to serverless and back, between runtimes and between hosts. On Node.js you need an adapter, one dependency and a line or two of code. You can also embed Hono in a Next.js project's API folder and later lift that folder out to stand alone without changes.
- **Speed.** Nikolay says it has the fastest router for Cloudflare Workers and for Deno, and even with the Node.js adapter it is three times faster than Express. There are five routers: RegExpRouter (the fastest), TrieRouter (supports all patterns), SmartRouter (the default, picks between those two), LinearRouter for one-shot environments like Fastly Compute, and PatternRouter, the smallest, for constrained environments.
- **Type safety and a generated client.** Export `typeof app` as a type, pass it to `hc` from `hono/client`, and you get a fully typed client for every endpoint's inputs and outputs. Nikolay calls it the killer feature: in a monorepo the frontend stays in sync with the API, and a public API can ship its client as an npm package.
- **Middleware.** `app.use(logger())`, CORS on a path, basic auth on POST only; built-ins for JWT, caching, compression, CSRF, ETag and secure headers, third-party ones for Sentry, tRPC and more. A custom middleware is one async function of `c` and `next`.
- **Validation and docs.** `zValidator` from `@hono/zod-validator` checks the query, body or params and hands you typed values via `c.req.valid()`. `OpenAPIHono` from `@hono/zod-openapi` records every route and serves OpenAPI docs at an endpoint like `/doc`, no generation step.

## Who should watch

TypeScript developers building APIs on serverless or edge platforms, and anyone who has been bitten by a platform's custom handler signature. The runtime half is a clear primer even if you never adopt Hono; the second half is a feature tour by an enthusiastic user, not the maintainer, so expect advocacy rather than trade-offs.

## Related Conf42 talks

- Adrian Machado (Zuplo) on why [your API needs to operate on the worldwide edge](https://www.conf42.com/Cloud_Native_2025_Adrian_Machado_api_network_distribution).
- Joe Zhou (DragonflyDB) on [end-to-end type safety across the full stack](https://www.conf42.com/JavaScript_2024_Joe_Zhou_76_typesafety_fullstack).
- Piotr Stepinski (infinitii ai) on [forecasting time series with Polars and Deno](https://www.conf42.com/Machine_Learning_2024_Piotr_Stepinski_forecasting_timeseries).

[Watch Nikolay Pryanishnikov's talk](https://www.conf42.com/Cloud_Native_2024_Nikolay_Pryanishnikov_hono_multiruntime_framework)

[Watch the talk on YouTube](https://youtu.be/ihgSwKq2OXY).

## Watch the talk

[Hono: Multi-Runtime Web Framework for the Edges](https://www.conf42.com/Cloud_Native_2024_Nikolay_Pryanishnikov_hono_multiruntime_framework) at Conf42 Cloud Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

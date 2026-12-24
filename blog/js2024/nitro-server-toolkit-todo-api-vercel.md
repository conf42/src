# Nitro is the server engine under Nuxt, and you can use it alone

Conf42 Blog, 2026-12-10. https://www.conf42.com/blog/js2024/nitro-server-toolkit-todo-api-vercel

In short: Iniubong Obonguko at Conf42 JavaScript 2024 on Nitro, the runtime-agnostic UnJS server toolkit, live-coding a cached todo API and deploying it to Vercel

If you have used Nuxt 3, you have already run Nitro without noticing. At Conf42 JavaScript 2024, Iniubong Obonguko, a software engineer, technical writer and Nitro community team member, showed the toolkit on its own: a typed todo API with file-based routes, a storage layer and route caching, built from a starter template and deployed to Vercel inside one session.

It is a practical introduction with a real live demo, including the parts where Postman refuses to cooperate and curl saves the day.

## What is Nitro, exactly?

A universal server toolkit for building type-safe web servers, usable as a standalone server or as the server engine of a full-stack framework. Besides Nuxt 3, it powers Analog, the Angular SSR framework, and Vinxi, which SolidStart is built on. Universal appears twice in its own description, and he explains why: Nitro is meant to be agnostic about both the runtime (Node.js, Bun, even service workers) and the host (Cloudflare, Vercel, Railway and others, picked by setting a preset).

Its four principles are agnostic at all costs, integrate rather than compete, deployment via presets, and web standards compatibility. "the aim of Nitro is to integrate, not compete," Iniubong Obonguko said at Conf42 JavaScript 2024.

## How much setup does a Nitro API need?

Close to none, which is the point of the demo. One command gives you TypeScript, routing and hot module reloading. Routes are files: drop `todos.post.ts` into the routes folder and the HTTP method in the filename does the rest; a dynamic route is a `todos/[id].get.ts` file. Utilities are auto-imported through `unimport`, and the output is tree-shaken and code-split.

The POST handler in the demo reads the request with `readBody`, returns a 400 on missing fields, and stores the list through Nitro's storage layer with `getItem` and `setItem`. In development that layer writes to a `.data/kv` folder in the project, so you can open your data as a file.

## Caching that you can watch break your test

The GET handler uses `defineCachedEventHandler` with a `maxAge` of one hour. He adds a second todo, fetches the list, and it isn't there, because the response is cached. Remove the cache and the new item appears. It is a small demo, but it is the clearest way to show that caching is on and where the cached handler output lands (a cache folder under the Nitro output).

For production he swaps the local driver for Vercel KV via the `@vercel/kv` package, configured in `nitro.config` under `storage`, pushes the repo to GitHub, imports it into Vercel and connects a KV store from the dashboard. The environment variables are set automatically; one redeploy later, a curl POST returns 201 and the GET returns the todo.

## What sits under Nitro?

The UnJS ecosystem: 63 packages with over 421 million monthly npm downloads, 49k+ GitHub stars and 200+ contributors, according to his slides. The engine room is h3, which provides the routing; unstorage is the storage layer; unplugin, ofetch and unimport fill in the rest.

Nitro v3 was on the way at the time of the talk, promising stable versions of the experimental WebSocket, tasks and database features, a smaller output bundle (partly by dropping the fetch polyfills kept for Node 18) and an experimental Vite integration.

## Who should watch?

JavaScript developers who want a backend that deploys to more than one host without rewrites, and Nuxt users curious about what runs their server routes. If you already know h3 and unstorage well, the demo will feel familiar.

## Related Conf42 talks

- Nikolay Pryanishnikov on [Hono, a multi-runtime framework](https://www.conf42.com/Cloud_Native_2024_Nikolay_Pryanishnikov_hono_multiruntime_framework) at Conf42 Cloud Native 2024.
- Joe Zhou on [full-stack type safety](https://www.conf42.com/JavaScript_2024_Joe_Zhou_76_typesafety_fullstack) at Conf42 JavaScript 2024.
- Allon Mureinik on [preventing DoS attacks in Node.js](https://www.conf42.com/JavaScript_2024_Allon_Mureinik_4_dosattacks_nodejs_prevention) at Conf42 JavaScript 2024.

[Watch Iniubong Obonguko's talk](https://www.conf42.com/JavaScript_2024_Iniubong_Obonguko_27_serversidejavascript_nitrojs_supercharging)

[Watch the talk on YouTube](https://youtu.be/8JYau_4BVRY).

## Watch the talk

[Supercharging Server side Javascript with NitroJS](https://www.conf42.com/JavaScript_2024_Iniubong_Obonguko_27_serversidejavascript_nitrojs_supercharging) at Conf42 JavaScript 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

# Delete the script tag and see if your Remix app still works

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/js2023/remix-apps-that-work-without-javascript

In short: Ken Snyder (Shoreline Health) at Conf42 JavaScript 2023 on the Remix philosophy - web standards and forms that work before, or without, JavaScript

Ken Snyder, Principal Engineer at Shoreline Health and co-founder of the UtahJS meetup, spent his Conf42 JavaScript 2023 talk arguing that the best parts of Remix are not Remix-specific at all. Lean on `Request`, `Response`, `fetch`, `FormData` and plain HTML forms, and you get an app that paints on the first response, works before hydration, and keeps working with JavaScript switched off entirely.

His reason for caring is not academic. Shoreline sends cancer patients educational material, and those patients often open one or two pages on a slow cellular connection. Every extra round trip before the content appears is a round trip a worried person waits through.

## What does a Remix app actually look like?

Most of the talk is a live build of a shopping list, about as small as a CRUD demo gets. `npx create-remix` scaffolds the app (Snyder notes over 100 community templates), and each file in `routes/` becomes a URL. A `loader` returns data with Remix's `json` helper; the component reads it with `useLoaderData`, and passing `typeof loader` gives you typed data on the client without writing a schema or a shared types file.

Mutations are just forms. A POST form hits an exported `action`, which reads `await request.formData()`. Return from the action and Remix calls the loader again and re-renders. The neat trick is buttons: give a `<button>` a `name` and a `value`, and clicking it behaves as if the form had a hidden input. That is how one route handles delete, load-into-cart and unload with no `onClick` anywhere. He stretches the same idea to a sortable, paginated, filterable user table where every control is a submit button, and with a GET form the whole state lands in the URL for free.

## Why does the first render beat a single page app?

A classic SPA ships HTML, then fetches a bundle, then fetches data, then paints. Remix bundles the loader, component and action for the server, so the first response arrives already rendered with data; the client bundle only hydrates, intercepting forms and links to fetch just what changed. Snyder's framing: with Remix the page is fully painted first and fully interactive shortly after, while a SPA needs several waterfalls before it paints anything.

Because it all speaks `Request` and `Response`, Remix runs on a long list of adapters: Cloudflare Workers, Deno, Bun, Netlify, Vercel, AWS Lambda, Express, Fastify and more. He counted 116 community stack repositories at the time.

## The IE11 problem that made it click

Shoreline integrates with a popular electronic medical records vendor whose desktop app embeds web content through Internet Explorer 11. Auditing every dependency for polyfills sounded miserable. Remix's own docs said its module scripts would not load in old browsers, and then that the app could still work in any browser ever made, because forms and links are plain HTML.

He demonstrates it: comment out the `<Scripts />` component in `root.tsx`, and the network tab goes quiet while adding items still works. Deleting breaks, because the action returned `null`; in a no-JS world an action should redirect, like a 2005 multi-page app. Snyder said at Conf42 JavaScript 2023 that "for the first several days that I use remix, I turned the script tags off completely just so I could kind of see and understand how these form mutations work". A good habit to steal.

## Future flags make upgrades boring

The last pillar is how Remix ships change: public RFCs on GitHub, and future flags. Snyder notes "There were six breaking changes between V one and V two", and each could be opted into one at a time (the error boundary syntax, for example) long before v2 shipped, so the major upgrade was mostly done before it arrived. He also previews the roadmap of the time: moving the build onto Vite as a plugin, loader and action middleware for auth checks, and better tools for optimistic UI.

## Who should watch

React developers who have only built SPAs, and anyone tired of a dependency per web API. The takeaway travels: learn the platform primitives, design forms that work before hydration, and think about the user on a bad network. Or, as he put it at Conf42 JavaScript 2023: "when I write remix route, I don't have to worry where my code runs."

## Related Conf42 talks

- Dave Bitter on [throwing a Remix party](https://www.conf42.com/JavaScript_2022_Dave_Bitter_remix_party) at Conf42 JavaScript 2022.
- Austin Gil on [super-powered HTML forms](https://www.conf42.com/JavaScript_2021_Austin_Gil_Super_Powered_HTML_Forms) at Conf42 JavaScript 2021.
- Tejas Kumar on [React Server Components](https://www.conf42.com/JavaScript_2023_Tejas_Kumar_react_server_components) at the same event.

[Watch Ken Snyder's talk](https://www.conf42.com/JavaScript_2023_Ken_Snyder_remix_philosophy)

[Watch the talk on YouTube](https://youtu.be/A-GwPQJ2wyQ).

## Watch the talk

[The Remix Philosophy is not Just for Remix](https://www.conf42.com/JavaScript_2023_Ken_Snyder_remix_philosophy) at Conf42 JavaScript 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

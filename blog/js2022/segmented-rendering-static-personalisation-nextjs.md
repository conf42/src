# Your paying customers deserve the static page too

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/js2022/segmented-rendering-static-personalisation-nextjs

In short: Eric Burel (LBKE - Vulcan) at Conf42 JavaScript 2022 on segmented rendering, static pages for personalised content via a tiny rewrite server

Most sites serve anonymous visitors a fast, prerendered page and logged-in, paying customers a slower one rendered per request. At Conf42 JavaScript 2022, [Eric Burel](https://www.conf42.com/JavaScript_2022_Eric_Burel_segmented_rendering), founder of LBKE in Montpellier and maintainer of Vulcan.js, named that the rich guest, poor customer problem and showed the fix he calls segmented rendering: one URL per segment plus a small rewrite server, so personalised pages can be static too.

He also teaches Next.js at Human Coders and is part of Devographics, the collective behind the State of JS surveys, and it shows: the talk is half rendering theory, half a working Next.js demo you can clone.

## What counts as personalisation?

Anything that adapts the site to who the user is, usually known from a cookie. His running example is a theme picker with three starter themes (fire, water, grass), but the same shape covers language, paid versus free content, and A/B test buckets. Each is a cookie whose value puts the user into a segment that many other users share.

## Why do customers get the slow page?

Burel lays out the rendering triforce in Next.js: client-side rendering, per-request server-side rendering, and static site generation. The first two are dynamic, so they can read the request and adapt, but they cost a computation per request or per interaction. Static generation is fast because the HTML already exists, and that's exactly why it can't adapt: by the time the request arrives, the page is done.

So teams use static renders for public pages and dynamic ones for personalised content. Personalised content is for the people who log in, pay and hand over their data, and they get the worse performance. Hence rich guest, poor customer.

## Why not just put the segment in the URL?

The first try is the familiar `/fr/` pattern: put the theme in a route parameter and prerender each variant. Fine for languages, broken for the rest. Users can edit the URL to reach paid content. They can see their A/B bucket, which ruins the test. And with several parameters the URL turns into a path like `/fr/dark/my-company/a/my-article`.

The second try adds a proxy server that reads the cookie and rewrites the URL on the server side. A rewrite, he stresses, not a redirect: the user never sees the parameter, can't alter it, and the server can compute it from a session token. That's the whole pattern. If 3 million users pick the fire theme, there's one render for all of them.

## What does it look like in Next.js?

Next.js middleware plays the proxy, running at the edge and written in JavaScript rather than Nginx config or an AWS gateway. The middleware reads the theme cookie, validates it, and rewrites the request to the matching variant. The page then uses `getStaticPaths` and `getStaticProps` to prerender each theme. He deliberately leaves the grass theme out of the prerendered paths to show incremental static regeneration filling it in on first request and caching it, which is also the answer to sites with too many variants to build ahead of time. A small bonus: the theme switch goes through an edge API route that sets the cookie, so the demo works with JavaScript disabled. The live demo and code are public (lbke/segmented-rendering-demo).

Vercel sells the same idea as edge personalisation; Netlify and Eleventy have their own edge takes. Burel prefers a vendor-neutral name.

## Is SSR really just caching?

His conclusion reframes the whole debate. "So static rendering is just server side rendering cached at build time," Eric Burel said at Conf42 JavaScript 2022. Per-request SSR is a cache miss. The cache key is the full request, not just the URL, and the middleware's job is to translate a request into a URL that works as that key. He bets on a future unified server-rendering API covering static, per-request and everything between, and notes that Next.js 13, released as he recorded, was already heading that way.

## Who should watch

Front-end and full-stack developers on Next.js or any Jamstack setup who run A/B tests, paywalls or i18n and have accepted slower pages for logged-in users as the price.

## Related Conf42 talks

- [Incremental Static Regeneration: Static sites on steroids](https://www.conf42.com/JavaScript_2021_Facundo_Giuliani_Incremental_Static_Regeneration) by Facundo Giuliani at Conf42 JavaScript 2021.
- [The Art & Science of AB Test Development](https://www.conf42.com/JavaScript_2021_Bill_Coloe_Art_Science_AB_Test_Development) by Bill Coloe at Conf42 JavaScript 2021.
- [Let's build a 0-cost invite-only website with Next.js and Airtable!](https://www.conf42.com/JavaScript_2022_Luciano_Mammino_0cost_website_nextjs_airtable) by Luciano Mammino at Conf42 JavaScript 2022.

[Watch the talk on YouTube](https://youtu.be/jay495FvTCk).

## Watch the talk

[Treat your users right with segmented rendering](https://www.conf42.com/JavaScript_2022_Eric_Burel_segmented_rendering) at Conf42 JavaScript 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

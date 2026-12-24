# Incremental static generation is not just a Next.js trick

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/js2021/isg-for-nuxt-on-layer0-edge

In short: Rishi Raj Jain (Layer0 by Limelight Networks) at Conf42 JavaScript 2021 on incremental static generation for Nuxt.js by caching SSR pages at the edge

Incremental static generation (ISG) usually arrives bundled with one framework and one host. At [Conf42 JavaScript 2021](https://www.conf42.com/js2021), Rishi Raj Jain, Solutions Engineer at Layer0 by Limelight Networks, showed the same idea working for Nuxt.js: render a page on first request, cache it at the edge, and serve every later visitor a static copy, without rebuilding the site.

It's a short, focused talk from a vendor's engineer, and the implementation runs on Layer0. Still, the pattern underneath, server-rendered once and edge-cached after, is the useful part, and he's upfront about its drawbacks.

## What is ISG, and why did it need freeing?

Next.js introduced the idea as Incremental Static Regeneration: create pages after the site is built, so you only build the pages you need but still get static speed on dynamic ones. He calls it the best of both worlds. The catch, in his framing, is that it's a feature of both your framework and your infrastructure, and some platforms support it only for Next.js. Layer0 describes itself as an all-in-one Jamstack platform to develop, deploy, preview and monitor front ends. "Our jam is to bring large and complex websites that serves up to millions of pages into subsecond loads," Rishi Raj Jain said at Conf42 JavaScript 2021.

## Two flavours of first visit

He uses the official Next.js static tweet example, which builds a page per tweet ID, to explain the two fallback modes:

- **fallback: true**: the first visitor to an unbuilt page gets a placeholder while the page builds in the background. The rendered page and its data response are cached, so the next visitor gets the static build.
- **fallback: blocking**, the preferred mode: the first request is server-side rendered and the browser waits for the finished page. Later visits are served the static HTML.

Either way, someone pays for the first render.

## What you gain, and what you give up

The benefits: pages on demand, a minimal static build, no full rebuild to add content, faster deployments, and on Layer0, purging by regular expression through the console or REST API, or keeping the cache across deployments.

The drawbacks, which he lists himself: the first user always sees a fallback or waits; some users will see stale data; and ISG breaks the immutability of deploys, since what's served depends on what was cached rather than only what was built. Layer0's answer to the last one is letting you choose whether the cache survives a deployment.

## How do you build it with Nuxt?

The demo rebuilds the static tweet idea around Medium: enter a Medium handle and get a page listing that user's posts. The first load fetches the page's data JSON, renders the page, and requests the same page again in the background so it lands in the edge cache. On reload, the timing comes in at 29 milliseconds.

The recipe has four steps:

1. **API routes**: Nuxt's `serverMiddleware` property in `nuxt.config` points at a custom Express server that does the data fetching.
2. **Dynamic pages**: a file such as `pages/blog/_slug.vue`, with `asyncData` for fetching, so the request is server-side rendered (or blocks client-side navigation) and users only see a finished page. Layer0 deployments expose an API URL environment variable for server-side fetches.
3. **Fetch the page again once mounted**, the step he calls the most critical: that second request ensures the page is built at the edge and ready to serve as if static.
4. **Configure Layer0's EdgeJS routes**: dynamic blog paths are cached at the edge with revalidation, not cached in the browser, served from the static folder when present, and otherwise rendered by the app, meaning Layer0 asks Nuxt to render the page and stores the result. API routes can get the same caching treatment.

## Who should watch

Nuxt and Vue developers who envied Next.js its ISR, and anyone weighing static builds against server rendering for a site with too many pages to prebuild. It's brief, so pair it with a longer ISR talk for the trade-offs.

Related Conf42 talks:

- Facundo Giuliani on [incremental static regeneration](https://www.conf42.com/JavaScript_2021_Facundo_Giuliani_Incremental_Static_Regeneration), also at Conf42 JavaScript 2021.
- Eric Burel on [segmented rendering](https://www.conf42.com/JavaScript_2022_Eric_Burel_segmented_rendering) at Conf42 JavaScript 2022.
- Colby Fayock on [scaling WordPress with Next.js](https://www.conf42.com/JavaScript_2021_Colby_Fayock_Scaling_WordPress_Nextjs), also at Conf42 JavaScript 2021.

[Watch Rishi Raj Jain's talk](https://www.conf42.com/JavaScript_2021_Rishi_Raj_Jain_Incremental_Static_Regeneration_ISG_and_ISR_Layer0_Nuxtjs)

[Watch the talk on YouTube](https://youtu.be/miMm7qGMqLw).

## Watch the talk

[Generate pages on demand: Incremental Static Generation (ISG) With Layer0 and Nuxt.js](https://www.conf42.com/JavaScript_2021_Rishi_Raj_Jain_Incremental_Static_Regeneration_ISG_and_ISR_Layer0_Nuxtjs) at Conf42 JavaScript 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

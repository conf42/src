# Your ISR cache will happily serve tenant A's page to tenant B

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/js2023/isr-cache-leaks-across-tenants

In short: Guilherme Dalla Rosa (MerCloud) at Conf42 JavaScript 2023 on moving a B2B storefront from one stack per customer to one multi-tenant Next.js app

Multi-tenancy in Next.js is easy right up to the moment your cache serves one customer's prices to another. At Conf42 JavaScript 2023, Guilherme Dalla Rosa, co-founder and CTO of MerCloud, explains how his team collapsed a B2B e-commerce storefront from one AWS stack per customer into a single Next.js app on Vercel, and the routing trick that keeps incremental static regeneration from mixing tenants.

## Why B2B storefronts are their own beast

MerCloud sells a B2B e-commerce platform to manufacturers, distributors, wholesalers and importers. That is a different shape from the shop where you buy one television and never come back: customer-specific pricing by tier or region, product-dependent tax rates, bulk orders and multi-layered approval chains, all for buyers who restock every week.

The MVP was a plain React app on AWS: Fargate behind a load balancer, a CDN in front, static assets and product images on S3. It worked well enough to onboard the first customers. The catch was that every tenant got its own copy of the whole stack, each sized for that customer's demand. Costs grew with every signature, onboarding meant deploying and configuring a new stack, deployments crawled because there were so many stacks to update and invalidate, monitoring was painful and performance was poor.

## One app, many domains

The rebuild went multi-tenant: one instance serving every customer, with data isolation chosen per need (fully isolated, fully shared or a hybrid, driven by tenant requirements like GDPR as much as by MerCloud's own). The stack became Next.js for the React expertise the team already had, deployed on Vercel for the edge network, preview deployments per branch and a serverless-first model where idle nights and weekends cost nothing. The existing API stayed on AWS.

The usual SaaS move, parsing the tenant from a subdomain, didn't fit. MerCloud's customers expose the storefront to their own buyers on their own domains, sometimes several domains per tenant. So there is a mapping table of domain to tenant. When a tenant adds a custom domain in the admin app, a routine registers it through the Vercel Domains API, and the tenant proves ownership with a DNS entry.

At request time, Next.js middleware running at the edge reads the host header, asks a global tenant API for the match and injects the tenant into a request header. Fetching from middleware adds latency to every response, so his advice is to cache that lookup in an edge key-value store and only hit the real API on a miss.

## How does ISR leak data between tenants?

This is the part worth the half hour. Incremental static regeneration caches a rendered page per URL with a TTL; after expiry the stale page is served while a fresh one renders in the background. Now put two tenants on the same path. User one from tenant A triggers the regeneration, user two from tenant B requests the same URL, and, as Guilherme Dalla Rosa said at Conf42 JavaScript 2023: "The answer here is user two will be served the version of the page that was generated for user one that belongs to tenant a, a different tenant."

The fix is to make every route tenant-aware: a dynamic segment for the tenant at the very root of the router, so each tenant's pages are cached under their own path. That puts the tenant ID in the URL, which nobody wants on a custom domain, so a rewrite in the Next.js config adds the segment internally while the browser keeps showing the clean URL. It is the same answer the long-running Next.js GitHub discussion eventually landed on, and the Vercel Platforms Starter Kit, which arrived after MerCloud had shipped, does domain-based routing, middleware rewrites and the Domains API in nearly the same way. MerCloud does its rewrites in the config rather than middleware because the first version was built on Next.js 10, before middleware existed.

The demo shows it working with two local domains pointing at localhost, each tenant getting its own cached page with a 60-second TTL. The template is public on GitHub as guidr/nextjs-multi-tenant.

## What changed, and what he'd tell you

The outcomes are qualitative, with no benchmark numbers: lower latency from the edge, no infrastructure to babysit, faster feature delivery, and tenant onboarding reduced to adding a record in the admin system. The lessons are sharper. Be careful with server-side rendering, since anything re-executed on every request is hard to cache. Make observability tenant-aware with consumption metrics, so when one tenant is under a DDoS you can find the noisy neighbour fast. And the classic, in his words: "don't do early optimization. You probably get it wrong and you have to redo it later."

## Who should watch

Anyone building SaaS on Next.js that serves customers on their own domains, and anyone about to turn on ISR in an app where two users can see different data at the same URL. It is a practical architecture story with a small demo, not a full treatment of data isolation.

## Related Conf42 talks

- Colby Fayock on [scaling WordPress with Next.js](https://www.conf42.com/JavaScript_2021_Colby_Fayock_Scaling_WordPress_Nextjs) at Conf42 JavaScript 2021.
- Luciano Mammino on [a zero-cost website with Next.js and Airtable](https://www.conf42.com/JavaScript_2022_Luciano_Mammino_0cost_website_nextjs_airtable) at Conf42 JavaScript 2022.
- Nageswara Rao Nelloru on [multi-tenant services](https://www.conf42.com/Platform_Engineering_2025_Nageswara_Rao_Nelloru_tenant_services_multi) at Conf42 Platform Engineering 2025.

[Watch Guilherme Dalla Rosa's talk](https://www.conf42.com/JavaScript_2023_Guilherme_Dalla_Rosa_architecture_ecommerce_platform)

[Watch the talk on YouTube](https://youtu.be/GrBGFzq_pMM).

## Watch the talk

[Building a Scalable Multi-Tenant Frontend Architecture for an E-Commerce Platform](https://www.conf42.com/JavaScript_2023_Guilherme_Dalla_Rosa_architecture_ecommerce_platform) at Conf42 JavaScript 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

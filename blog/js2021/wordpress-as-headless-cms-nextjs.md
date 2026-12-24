# Keep WordPress for the editors, serve the readers static files

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/js2021/wordpress-as-headless-cms-nextjs

In short: Colby Fayock (Applitools) at Conf42 JavaScript 2021 on running WordPress headless behind Next.js, so every page is built at compile time and served from storage

WordPress is still where most content lives, so stop fighting it and stop letting it serve your pages. At Conf42 JavaScript 2021, Colby Fayock, Developer Advocate at Applitools, shows how to keep WordPress as the editing tool, pull its content through WPGraphQL at build time, and ship a fully static Next.js site that scales the way a bucket of files scales.

The talk is a pitch plus a demo: why headless WordPress still makes sense, then a fresh site spun up from his open source Next.js WordPress Starter, then a smaller starter dissected line by line.

## Why bother with WordPress at all?

He opens by addressing the CMS in the room. Citing BuiltWith, he notes that almost 35% of the top 1 million sites run WordPress, and that it's detected on at least 28 million sites. Developers may cringe, but clients already know the editor, the plugin ecosystem is enormous, and almost any problem you hit has a search result. Many newer headless CMSs, he argues, are built for developers, which is a poor fit when the people publishing aren't technical.

What WordPress is bad at is serving traffic. Every page is a server hit; caching plugins help but still serve from a server; and the day a post goes viral is the day your readers pay for it in timeouts.

## What does going static actually buy you?

He frames it with three of the AWS Well-Architected concerns: performance, reliability and cost. A static HTML file from storage or a CDN is just fast, and it doesn't fall over. "That static site will survive that Reddit hug of death when your post ultimately goes viral," Colby Fayock said at Conf42 JavaScript 2021.

On cost he is blunt: "Storage is cheap. It's really, really cheap." The WordPress server is still there, but it now only answers content editors and build-time requests, so its traffic drops to almost nothing.

## How does the plumbing work?

WordPress has shipped a REST API since 4.7, so it can already act as a headless CMS. Colby goes one step further with WPGraphQL, a plugin created by Jason Bahl, which adds a GraphiQL explorer to the dashboard. In the demo he clicks together a query for posts (id, slug, title, excerpt, content) and gets content back as an HTML string, which means WordPress still decides what a post's markup looks like.

On the Next.js side the key choice is getStaticProps over getServerSideProps. The server-side version renders on every request; the static version runs at compile time, so the visitor gets a file from storage. Individual posts use a dynamic route file named after the post slug, with getStaticPaths listing every slug at build time and getStaticProps fetching each post by that slug through Apollo Client.

## What about search on a static site?

The WordPress API has search, but calling it at runtime would defeat the point. His fix is a custom webpack compiler in the starter that fetches every post at build time and writes a static search index, which the browser loads into memory or fetches asynchronously when someone searches. It's a neat trick, and a good example of pushing work to build time.

## What comes in the box?

The Next.js WordPress Starter is created with yarn create next-app from the GitHub template, then pointed at the WordPress GraphQL endpoint through an environment variable in a local env file. On the first yarn dev it pulled posts from a fresh WP Engine instance and also generated social sharing images, the search index, a sitemap and an RSS feed. It works with plugins such as Yoast and ACF. Because the full starter is a lot of code for a short talk, he then spins up a second, basic starter that does the same data fetching with far less around it.

His closing line sets the scope fairly: "the goal here wasn't to get you all over to jump over to WordPress, but to show you the flexibility of it and why it's still compelling."

## Who should watch

Front-end developers inheriting a WordPress client, agencies whose editors won't give up the WordPress admin, and anyone new to Next.js data fetching who wants to see getStaticProps and getStaticPaths used on a real CMS. If you already run a headless setup, the search index trick is the part to take home. Note it predates incremental regeneration being the default answer to stale static content.

## Related Conf42 talks

- Facundo Giuliani on [Incremental Static Regeneration](https://www.conf42.com/JavaScript_2021_Facundo_Giuliani_Incremental_Static_Regeneration), the same event's answer to rebuilding static pages.
- Juan Felipe Gomez on [CMSs and the Jamstack](https://www.conf42.com/JavaScript_2023_Juan_Felipe_Gomez_cms_jamstack_innovation_web_dev) at Conf42 JavaScript 2023.
- Colby Fayock's earlier talk on [maps with React and the Jamstack](https://www.conf42.com/JavaScript_2020_Colby_Fayock_maps_impact_react_jamstack) at Conf42 JavaScript 2020.

[Watch Colby Fayock's talk](https://www.conf42.com/JavaScript_2021_Colby_Fayock_Scaling_WordPress_Nextjs)

[Watch the talk on YouTube](https://youtu.be/8QDxFmm0y50).

## Watch the talk

[Scaling WordPress with Next.js](https://www.conf42.com/JavaScript_2021_Colby_Fayock_Scaling_WordPress_Nextjs) at Conf42 JavaScript 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

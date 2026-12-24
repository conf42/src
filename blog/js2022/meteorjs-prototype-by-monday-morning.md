# When the client wants a working prototype by Monday, Meteor.js

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/js2022/meteorjs-prototype-by-monday-morning

In short: Arman Murzabulatov (Rabobank) at Conf42 JavaScript 2022 on why Meteor.js suited a fast-pivoting startup, plus a live React and MongoDB to-do app build.

Some startups pick a stack for scale. Arman Murzabulatov's picked one for weekends. At Conf42 JavaScript 2022, the Rabobank Senior Software Engineer (and former co-founder and CTO of a SaaS startup) explains why Meteor.js fit a company that went from a Startup Weekend hackathon through an incubator, an accelerator and demo days in four or five months, then builds a reactive to-do app with React and MongoDB on screen to prove the point.

Fair warning on scope: the abstract promises a look at trade-offs against traditional stacks and a strategy for migrating off Meteor later. The talk is mostly the startup story and the official Meteor tutorial, live, with migration covered in a sentence. Watch it for the second part.

## What does a startup need from a stack?

His requirements came straight from the constraints. No budget for dedicated developers meant students, interns and freelancers, so one language across the whole stack, and ideally one person able to handle all of it. A quick learning curve to onboard fresh graduates. Rapid prototyping, because as Arman Murzabulatov said at Conf42 JavaScript 2022, "you would need to show working prototype by Monday morning." And a prototype that can grow into the product, not one you throw away once the market niche is found.

One more constraint was specific to them: the product was a personality-assessment platform handling data close to mental-health records, so they couldn't put it on someone else's cloud and needed full control over hosting. Meteor ticked every box. It's a full-stack JavaScript framework on Node.js and MongoDB, cheap to self-host, and it works with React, Vue, Svelte or its own Blaze. His slides say steep learning curve, but he means the friendly kind: about a week to go from zero to 90%. It starts as a monolith, which he says you can decompose later.

## The demo: CRUD from scratch

`meteor create` scaffolds an app with React by default; `meteor run` serves it on localhost:3000. The layout is client, server and imports (UI components and API code). Hot module replacement is on out of the box, so edits land in the running app with state intact.

From there he follows the official tutorial step by step:

- **Collections.** Declare a Mongo collection for tasks in imports/api. Meteor has already set up MongoDB for you. A `Meteor.startup` hook seeds it with a few tasks if it's empty.
- **Reading.** Replace the hard-coded array with `useTracker` from the react-meteor-data package, which ships in the React skeleton. Data changes trigger re-renders, so the list on screen is live from MongoDB. He inspects the same documents with `meteor mongo` or NoSQLBooster on port 3001.
- **Creating.** A small form component with `useState`; on submit, ignore empty text, insert the trimmed text with a createdAt timestamp, reset. Sort by createdAt descending, in standard MongoDB syntax, so new tasks go on top.
- **Updating.** A checkbox toggles an isChecked field with a Mongo `$set`. Refresh the browser and the state is still there.
- **Deleting.** A cross button calls remove by id. The demo also includes a live bug where the delete button toggles the checkbox instead, because the wrong handler was wired up. It is the most relatable moment of the talk.
- **Filtering.** A hide-completed toggle adds a not-equal-to-true query on isChecked.

## What the demo skips

Writing to collections straight from the client is tutorial-grade convenience. Arman notes that he skipped Meteor methods and publications, which are what secure the backend, and accounts (email and password, GitHub, Facebook logins). The tutorial covers both, and you'll need them before anything goes near production.

## Who should watch

Founders and solo developers choosing a stack for an MVP, and anyone curious how Meteor's reactivity feels with React hooks. If you already know Meteor, there's little new; if you want the trade-off analysis the abstract mentions, you'll have to do it yourself.

## Related Conf42 talks

- Anton Kalik on [the stack behind a translator words app](https://www.conf42.com/JavaScript_2022_Anton_Kalik_words_translation_multilanguages), from the same event - the hand-assembled alternative with Koa, GraphQL and MongoDB.
- Sam Williams on [a serverless-first SaaS startup in 30 days](https://www.conf42.com/Cloud_Native_2023_Sam_Williams_serverless_first_saas_startup_in_30_days) at Conf42 Cloud Native 2023.
- Vladi Stevanovic on [a Node.js app for real-time collaboration](https://www.conf42.com/JavaScript_2023_Vladi_Stevanovic_nodejs_app_realtime_collaboration) at Conf42 JavaScript 2023.

[Watch Arman Murzabulatov's talk](https://www.conf42.com/JavaScript_2022_Arman_Murzabulatov_meteorjs_framework_hyper_prompt_development)

[Watch the talk on YouTube](https://youtu.be/bME9Yux-z-0).

## Watch the talk

[MeteorJS as a framework for hyper prompt development](https://www.conf42.com/JavaScript_2022_Arman_Murzabulatov_meteorjs_framework_hyper_prompt_development) at Conf42 JavaScript 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

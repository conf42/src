# A 100 KB library that stands in for your whole backend

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/js2023/crudit-mongodb-backend-in-an-edge-function

In short: Daniele Fontani and Daniele Ciulli (Sintra Digital Business) at Conf42 JavaScript 2023 on Crudit, a multi-tenant REST API over MongoDB in one edge function

Some apps don't deserve a backend team. At Conf42 JavaScript 2023, Daniele Fontani (CTO) and Daniele Ciulli (Software Developer) of Sintra Digital Business presented Crudit, an open-source JavaScript library of roughly 100 KB that turns an Express handler in a serverless function into a multi-tenant REST API over MongoDB Atlas. The pitch: a frontend developer ships a working app without writing, hosting or operating a backend.

## Who is the modern stack too expensive for?

Fontani opens with an honest accounting of the architecture most of us now default to: a single-page app talking to a fleet of microservices, message queues, a relational store, a cache. He likes it. Best-of-breed tools, teams working in parallel, specialists doing what they do best.

The bill shows up elsewhere. You need several teams or competencies, a single person can no longer do the job, and when something breaks it starts in the backend and surfaces in the frontend, so finding it takes a while. The people who feel this most are low-budget projects, small companies and startups: the quick-and-dirty app that used to take a weekend now needs an org chart. Crudit is the Daniele pair's answer to whether a web app can still be built with ease. Fontani's goals for it: run in the free tiers of Azure, AWS or Vercel, stay easy to customise, and as he put it, "we want to avoid license fees".

## What does Crudit actually do?

Ciulli then walks through the features, one config object at a time.

- **CRUD with tenancy built in.** Mount Crudit on an Express app inside a Vercel edge function, give it a database connection, and every request becomes a REST call: POST creates, GET reads, PUT updates, DELETE deletes. Each user writes to their own MongoDB database, and the request path picks the collection. User Daniele posting to a path called prova lands in Daniele's database, in the prova collection, and nobody else can read it.
- **Custom endpoints.** Override a route with your own handler and a login-required flag. That is how you add login and registration, with whatever auth method you trust.
- **Server-side validation.** Scope rules to a database and collection by name or by regex (for example, only the admin users' databases), with the schema written in validator.js syntax. Bad data never reaches the collection.
- **Hooks on events.** Functions that fire on database events and can block the write. His example is a before-save hook that could call a third-party service to check a customer's billing details and throw an error back to the client if they fail; the demo logs who wrote what, and when, into a logs database.
- **Mutations.** Register a migration once, then apply it to a single database, to one database with every mutation not yet run, or to all databases at once. A flag decides whether one failing mutation stops the run. For a multi-tenant app, that last mode is how you change a document shape across your whole customer base.

The DevOps story is that there isn't one. Crudit runs in any Node.js-compatible runtime: Lambda, Google Cloud Functions, Azure Functions, edge functions. Daniele Ciulli said at Conf42 JavaScript 2023: "You don't need to think about scaling, you don't need to think about dimensioning your server because it's all handled by the cloud."

## When should you not use it?

This is the most useful slide in the talk, and plenty of library authors skip it. Crudit is the wrong tool for apps built around media assets (no asset support yet), strongly relational data (it is document-only), heavy business logic, a hard split between business logic and data, or anyone who needs a back-office UI, which you would have to build yourself. It fits frontend-driven full-stack JavaScript apps, Node.js plus MongoDB projects, and exploratory or hobby projects where staying inside the free tiers brings the cost to zero.

The roadmap at the time: configuration imported from YAML and JSON (handy for bulk-editing mutations), media assets stored in a bucket without a custom endpoint, and, of course, more GitHub stars. The package installs with `npm i crudit`.

## Who should watch

Frontend developers who keep writing the same thin Express-plus-Mongo layer for side projects, and anyone building a small multi-tenant tool on a startup budget. If your data model has joins in it, the talk will tell you so itself.

## Related Conf42 talks

- Roman Boiko on a [serverless backend for frontend on AWS](https://www.conf42.com/JavaScript_2022_Roman_Boiko_serverless_backend_frontend_aws) at Conf42 JavaScript 2022.
- Joe Karlsson on [MongoDB schema design best practices](https://www.conf42.com/JavaScript_2020_Joe_Karlsson_mongodb_schema_design) at Conf42 JavaScript 2020.
- Gareth McCumskey on [how serverless is changing the world for developers](https://www.conf42.com/JavaScript_2022_Gareth_McCumskey_serverless_changing_world).

[Watch Daniele Fontani and Daniele Ciulli's talk](https://www.conf42.com/JavaScript_2023_Daniele_Fontani_Daniele_Ciulli_frontend_unchained_develop_apis)

[Watch the talk on YouTube](https://youtu.be/_QPC8f_B4EM).

## Watch the talk

[Frontend unchained: how to develop your APIs without a backend](https://www.conf42.com/JavaScript_2023_Daniele_Fontani_Daniele_Ciulli_frontend_unchained_develop_apis) at Conf42 JavaScript 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

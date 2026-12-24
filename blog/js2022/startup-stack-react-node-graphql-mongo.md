# A side-project startup stack for about $70 a month

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/js2022/startup-stack-react-node-graphql-mongo

In short: Anton Kalik (Amenitiz) at Conf42 JavaScript 2022 on the stack behind a word-translation app - Koa, Apollo GraphQL, MongoDB, React and AWS.

How much stack does a small startup really need? Anton Kalik, Senior Software Engineer at Amenitiz, answers with a concrete example at Conf42 JavaScript 2022: the backend and desktop client for a word-translation and vocabulary-training app that his brother started as an iOS app. It's a full-stack JavaScript tour - Koa and Apollo Server over MongoDB, a React client with Apollo Client, all on AWS - built in about three months and running for roughly $65 to $70 a month at the start.

It's a show-and-tell rather than a set of new ideas, and the value is in seeing every layer wired together in one place.

## Start with the algorithm, then the architecture

His first step wasn't choosing tools. It was writing the basic logic for the problem at small scale, then growing that into an architecture that can scale. The resulting picture is plain: a database, a server, and clients (desktop React now, with room for React Native or native iOS and Android). He runs three AWS instances - client, server and database - connected through Route 53, with security rules and nginx in front. Locally, Docker Compose brings up Mongo.

## The server: Koa, Apollo, resolvers

He picked Koa over Express because, in his opinion, it's simpler and faster and its middleware chain is easy to follow. The Koa app connects to the database, adds middleware (graphql-upload for file uploads among them), and mounts Apollo Server on an `/api/v1/graphql` path.

Apollo builds an executable schema from type definitions and resolvers, formats errors, and builds a context per request. That context is where auth lives: the token comes from the Authorization header, gets validated, and the resulting session (or null) is passed to every resolver along with the models. Resolvers then split into queries for reads and mutations for writes, with subscriptions possible. Whatever a resolver returns has to match the shape the GraphQL schema declares.

The data model is small and multi-language: a word has an id, a creation date and translations (a language code plus a value), and belongs to a stack, the collection a user trains with. A stack has a title, an optional subtitle, a creation date, its words and its author. His example resolver fetches the words of a stack with cursor-based pagination; a mutation updates the user and then returns fresh statistics by reusing an existing query.

## The client: Apollo Client, context, styled-components

On the React side the tree is a stack of providers: Apollo Provider with the Apollo Client, a context provider for global state (useReducer with actions and dispatchers rather than Redux), a styled-components theme provider for light and dark themes, and global styles. He notes you could lean on Apollo's own cache for state instead; he prefers keeping state, queries and styles in separate places.

The Apollo Client is assembled from links: an HTTP link to the server's GraphQL path, an error link that surfaces GraphQL and network errors, and an auth link that adds the token to the Authorization header. The cache is set up for relay-style pagination on the list fields, so infinite scrolling through a word list fetches more as you go. GraphQL fragments built from schema types (a user fragment, a word fragment) are reused across `useQuery` calls such as fetching the session, while a sign-up mutation just asks for the token and user id.

## A folder rule worth copying

It's "very important to keep good structure in your applications," Anton Kalik said at Conf42 JavaScript 2022, and his one strong rule is about components: every component gets a capitalised folder with an `index.js` implementation, a unit test and a styled-components file, always the same three. Components (reusable, atomic) and views (what a route shows) live in separate folders but follow the same pattern. On the server, resolvers, mutations and utilities get the same treatment.

## The rest of the toolbox

Nodemailer for transactional email such as password resets, PM2 to keep the server running in production, CircleCI for deployment, Jest for unit tests plus Testing Library or Enzyme for React. His advice for choosing: when you need to ship a startup fast, pick familiar, well-supported tools. Postgres instead of Mongo works too; you'll just want an ORM.

## Who should watch

Developers about to build their first full-stack JavaScript product who want a reference wiring of GraphQL end to end, auth context included. Experienced GraphQL users will find it familiar territory.

## Related Conf42 talks

- Mayank Kumar on [internationalisation and localisation](https://www.conf42.com/JavaScript_2022_Mayank_Kumar_Internationalisation_i18n_localisation_l10n), from the same event.
- Roy Derks on [web apps of the future with TypeScript and GraphQL](https://www.conf42.com/JavaScript_2022_Roy_Derks_web_apps_future_typescript_graphql), from the same event.
- Joe Karlsson on [MongoDB schema design](https://www.conf42.com/JavaScript_2020_Joe_Karlsson_mongodb_schema_design) at Conf42 JavaScript 2020.

[Watch Anton Kalik's talk](https://www.conf42.com/JavaScript_2022_Anton_Kalik_words_translation_multilanguages)

[Watch the talk on YouTube](https://youtu.be/aEaRQaSEP20).

## Watch the talk

[Translator Words App on Javascript](https://www.conf42.com/JavaScript_2022_Anton_Kalik_words_translation_multilanguages) at Conf42 JavaScript 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

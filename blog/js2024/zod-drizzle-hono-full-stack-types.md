# Write the validator once, infer every type from client to database

Conf42 Blog, 2026-12-09. https://www.conf42.com/blog/js2024/zod-drizzle-hono-full-stack-types

In short: Joe Zhou (DragonflyDB) at Conf42 JavaScript 2024 on end-to-end TypeScript type safety with Zod, Drizzle and Hono, no GraphQL or Swagger DSL needed

The fastest way to make TypeScript types lie is to write them by hand next to a validator that says something slightly different. At Conf42 JavaScript 2024, Joe Zhou, Developer Advocate at DragonflyDB, shows the alternative: define the shape once as a runtime validator, infer the types from it, and chain that from the database table through the HTTP handler to a typed client. The stack is Zod, Drizzle and Hono, with no GraphQL schema, no Swagger file and no code generation.

The running example is a bookstore API, "maybe like the next Amazon", and it's built up one layer at a time.

## Why bother with runtime validation in TypeScript?

Because types vanish at runtime and JSON from a client doesn't care what you declared. He's a backend developer by history, across JavaScript, TypeScript, Go and Rust, with a strong preference for statically typed languages: knowing the payload has the right shape and every field is valid is what lets him sleep at night.

He starts with the built-in utility types as a warm-up. `Omit<BookRecord, 'id'>` gives a `BookRequest` without the server-generated ID, `Pick<BookRecord, 'title'>` a `BookPreview`, and `Readonly<BookRecord>` an immutable record. Angle brackets operate on types; round brackets on values. Useful, but none of it checks that an ISBN is actually an ISBN.

## Zod: the validator is the source of truth

With Zod, `bookRecord` is a value: `z.object({ id: z.string().uuid(), ISBN: z.string().regex(...), ... })`. Call `bookRecord.parse()` on an object missing fields or with a non-UUID author ID and it fails. Then `z.infer<typeof bookRecord>` hands you the TypeScript type, and `bookRecord.omit({ id: true })` gives you a request validator and, by inference, its type. One definition, no drift.

He's candid about the ISBN regex: an LLM wrote it, probably not the strictest one, but good enough for the demo.

## Drizzle: start at the table

Drizzle defines the `books` table in code (primary key, non-null columns, a date mode for the timestamp), and its Zod integration derives an insert schema from the table. On top go the rules a database column doesn't express easily: default the ID to a UUIDv7 if missing, require a title of at least one character, accept only books published after 2000 (arbitrary, he admits), match the ISBN regex, and keep stock at zero or above.

The request schema is then derived from the insert schema: drop the ID, and swap the publication date for a string that's parsed into a date, since JSON doesn't carry dates. Two layers of validators, request and pre-insert, each with an inferred type nobody typed by hand. Is that too much validation? "I do validation everywhere when necessary," Joe Zhou said at Conf42 JavaScript 2024. It costs some compute; how much you want depends on how paranoid your system requirements are.

## Hono: typed server, typed client

Hono runs on standard web APIs, so the same app runs on Node.js, Deno and Bun. The `POST /books` handler uses Hono's Zod validator middleware with the request schema, so bad payloads are rejected before your code runs, and `c.req.valid('json')` comes back typed as the inferred `BookRequest`. Before insertion, parsing again with the insert schema fills in the UUID.

The trick that closes the loop is exporting `typeof` the route. On the frontend, Hono's client takes that server type and the base URL and returns a strongly typed client: it knows `/books` exists, that it accepts POST, and what the JSON body must look like. Use GET by mistake or misspell a field and the compiler tells you before you run anything.

## What about the cache, GraphQL and tRPC?

For the cache layer, Redis OM works with Dragonfly too, since Dragonfly is Redis-compatible, but there's no Zod integration yet. His pragmatic take: if you're caching blobs rather than editing individual fields, a plain string value is fine. In the vendor part, he says Dragonfly's multi-threaded architecture handles 25 times more throughput on a single multi-core instance, where mostly single-threaded Redis uses one core, with JSON and search built in rather than added as modules.

On alternatives: GraphQL and Swagger are great when several languages consume your API, but they bring their own DSL and usually code generation. tRPC gives client-server type safety too, but doesn't expose a standard HTTP API. If you're the only consumer, tRPC may suit you better; if others will call your API, Hono keeps plain HTTP and you still get full type safety on your own client.

## Who should watch

TypeScript developers who maintain types and validation separately and are tired of the two disagreeing. The code is small and incremental, so it's easy to lift into a real project.

## Related Conf42 talks

- Kacper Szewczyk on [how TypeScript improves developer experience](https://www.conf42.com/JavaScript_2024_Kacper_Szewczyk_31_typescript_developerexperience_improvement) at Conf42 JavaScript 2024.
- Nikolay Pryanishnikov on [Hono, the multi-runtime framework](https://www.conf42.com/Cloud_Native_2024_Nikolay_Pryanishnikov_hono_multiruntime_framework) at Conf42 Cloud Native 2024.
- Roy Derks on [the future of web apps with TypeScript and GraphQL](https://www.conf42.com/JavaScript_2022_Roy_Derks_web_apps_future_typescript_graphql) at Conf42 JavaScript 2022.

[Watch Joe Zhou's talk](https://www.conf42.com/JavaScript_2024_Joe_Zhou_76_typesafety_fullstack)

[Watch the talk on YouTube](https://youtu.be/rQ6lkzxWrsM).

## Watch the talk

[TypeScript's Magic: Achieving End-to-End Type Safety Across the Full Stack](https://www.conf42.com/JavaScript_2024_Joe_Zhou_76_typesafety_fullstack) at Conf42 JavaScript 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

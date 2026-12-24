# GraphQL on FastAPI, from the first schema to federation

Conf42 Blog, 2026-12-07. https://www.conf42.com/blog/python2025/graphql-on-fastapi-from-schema-to-federation

In short: Aby M Joseph and Jayalekshmi K S of UST at Conf42 Python 2025 on pairing GraphQL with FastAPI and Graphene, then federating microservices behind one graph.

REST gives every client the same plate of food, whether it wanted the whole meal or one chip. At Conf42 Python 2025, [Aby M Joseph and Jayalekshmi K S](https://www.conf42.com/Python_2025_Aby_M_Joseph_Jayalekshmi_K_S_graphql_microservices_fastapi), both Product Engineers at UST, showed how GraphQL fixes that mismatch, how FastAPI hosts it with a few lines of Graphene, and how GraphQL Federation lets several Python services answer as one graph.

The pair build Strollby, a travel platform, on GraphQL microservices in Python, and they are part of a Python community in Kerala. This is an introduction: if you have never written a GraphQL schema, it is a tidy first half hour. If you run Apollo Federation in production, skip to the last section of the video.

## Overfetching and underfetching are the real bill

The talk starts with the two classic REST failures. Underfetching: you need a user and their posts, so you call `/users` and then `/posts`, paying for two round trips. Overfetching: you need a first name, and `/users` hands you the address, the email and everything else, which hurts most on a phone with a weak signal. Add a web app, a mobile app and a dashboard that each want different fields, and teams end up versioning the API just to avoid breaking old clients.

GraphQL answers with a single `/graphql` endpoint and a schema that acts as the contract between front end and back end. The client asks for exactly the fields it wants; the server resolves them from whatever sits behind it (a user database, an order service, a third-party transaction API) and returns one JSON response.

## Queries, mutations, subscriptions, and a burger

Joseph walks through the three operations: queries to read, mutations to change data and get the new values back in the same response, and subscriptions that hold an open connection so the server pushes updates (notifications, dashboards) instead of the client polling.

The memorable bit is the restaurant analogy. REST is the fixed menu: you get the whole classic burger with lettuce, tomato and cheese. GraphQL is the place where you name your toppings. The waiter is the schema, telling you what toppings exist; the chef is the resolver, cooking only what you ordered. It is a good analogy to steal for the next time a product manager asks why the mobile team wants GraphQL.

On the Python side he splits libraries into code-first (Graphene, Strawberry: types and resolvers are Python classes) and schema-first (write SDL, implement resolvers in Python), the latter for teams that want the schema separate from the business logic.

## FastAPI does the plumbing

Jayalekshmi K S takes the FastAPI half. The stack she describes: Starlette underneath for routing, middleware and concurrency; Pydantic driven by type hints for validation and serialisation; Uvicorn with uvloop as the ASGI server. On top come OpenAPI and JSON Schema generation, Swagger UI docs, async support, dependency injection and middleware.

The demo is deliberately small. Import Graphene, FastAPI, Uvicorn and starlette-graphene3; define a `Post` type with an ID, a title and a summary; add a `Query` class whose resolver returns a hardcoded post; mount the GraphQL app at `/graphql`. Running a query for id, title and summary returns exactly those fields. The hardcoded resolver is where your database call would go.

## Federation: each service owns its fields

The closing section is the one microservice people should watch. With GraphQL Federation, a router sits in front of several GraphQL services and presents a single graph. Her example `Post` type gets its title from a post service, its reviews from a review service and its author from a user service. Each service defines only what it owns, and the federation layer stitches the response together, so the client never writes join logic. The speakers say plainly that there is much more to learn here; treat it as the map, not the territory.

## Who should watch

Python backend developers weighing GraphQL for a new service, and REST teams tired of versioning endpoints for each new client. Engineers already running federated graphs will find the basics familiar.

## Related Conf42 talks

- [Empowering Kubernetes Workloads with GraphQL](https://www.conf42.com/Kube_Native_2023_Akshay_Bhat_graphql_efficiency_flexibility) by Akshay Bhat of Hasura at Conf42 Kube Native 2023.
- [Web applications of the future with TypeScript and GraphQL](https://www.conf42.com/JavaScript_2022_Roy_Derks_web_apps_future_typescript_graphql) by Roy Derks at Conf42 JavaScript 2022, the same idea from the front-end side.
- [Writing queryable APIs with MicroProfile GraphQL](https://www.conf42.com/Enterprise_Software_2021_Phillip_Krger_queryable_apis_microprofile_graphql) by Phillip Krüger of Red Hat at Conf42 Enterprise Software 2021, for the Java comparison.

[Watch Aby M Joseph and Jayalekshmi K S's talk](https://www.conf42.com/Python_2025_Aby_M_Joseph_Jayalekshmi_K_S_graphql_microservices_fastapi) or the [YouTube recording](https://youtu.be/NUul_Ux8S4k).

## Watch the talk

[Building GraphQL Microservices Using FastAPI](https://www.conf42.com/Python_2025_Aby_M_Joseph_Jayalekshmi_K_S_graphql_microservices_fastapi) at Conf42 Python 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

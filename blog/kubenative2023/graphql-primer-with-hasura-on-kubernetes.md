# One query, one endpoint - a GraphQL primer for Kubernetes teams

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/kubenative2023/graphql-primer-with-hasura-on-kubernetes

In short: Akshay Bhat (Hasura) at Conf42 Kube Native 2023 on GraphQL basics and running the Hasura GraphQL Engine on Kubernetes

Akshay Bhat, Developer Advocate at Hasura, spent his Conf42 Kube Native 2023 slot on the case for GraphQL as the API layer for workloads running on Kubernetes, and on Hasura's GraphQL Engine as the way to get one without writing the resolvers yourself. The core idea fits in one sentence, and he gives it: with GraphQL, "the key idea is to post a query to an HTTP endpoint instead of hitting different HTTP endpoints for different resources."

Set expectations correctly. This is a short introductory talk and a vendor talk: most of it explains GraphQL from scratch, the Kubernetes part is an overview, and the closing section is about Hasura. The abstract promises more depth on combining the two than the recording delivers.

## Why GraphQL instead of another REST endpoint?

Bhat uses the classic example: fetching a user's profile and their address. In REST that is two resources and two calls. In GraphQL it is one query, posted to one URL, that names exactly the fields you want (id, name, address, street, city) and gets back JSON in the same shape as the query. You think of your data as a graph, not a list of URLs.

He lists four benefits:

- **No over-fetching**, because the client names the fields.
- **Fewer round trips**, because related data comes back in one call.
- **Less waiting on the API team**: a front-end developer who needs one more field does not need a new endpoint built for them.
- **Self-documenting schemas**, which is what lets tooling do autocompletion, exploration and code generation.

His mapping for REST people: GET becomes a query, POST becomes a mutation, and subscriptions, for watching data change, have no clean REST equivalent.

## Where does Kubernetes come in?

He gives a quick tour of Kubernetes as the orchestrator (scheduling, scaling, self-healing restarts, the control plane and worker nodes), then names two pain points for teams building on it: data retrieval and API complexity, which he says grow faster than linearly with cluster size. His answer is GraphQL's three verbs: flexible queries for retrieval, mutations to create, update and delete through one well-formed request, and subscriptions for real-time updates in monitoring and management. The agenda promised case studies; in the recording they stay at this level, without a specific deployment walked through.

## What does Hasura add?

Hasura's GraphQL Engine connects to your data sources, such as Postgres or existing REST APIs, and generates the GraphQL schema for you, so the boilerplate for fetching, filtering and pagination disappears. On top of that he highlights subscriptions for live updates, fine-grained authorization rules on the schema, and built-in monitoring and observability of the API.

The demo is brief: Hasura's guide for running the engine on Kubernetes, then a Postgres database connected, its orders and assignment tables tracked, and a query run against them from the console. The links he leaves behind are Hasura's Introduction to GraphQL tutorial and its Kubernetes deployment guide.

## Who should watch?

Kubernetes and back-end engineers who keep hearing GraphQL in design reviews and want the 15-minute version, or teams already sitting on Postgres who want to know what Hasura does before they try it. If you already run GraphQL in production, the more architectural talks below will serve you better.

## Related Conf42 talks

- Roy Derks on [TypeScript, GraphQL and the future of web apps](https://www.conf42.com/JavaScript_2022_Roy_Derks_web_apps_future_typescript_graphql) at Conf42 JavaScript 2022.
- Priya Singh on [composable architecture with GraphQL](https://www.conf42.com/Site_Reliability_Engineering_2022_Priya_Singh_evolution_of_composable_architecture_graphql) at Conf42 SRE 2022.
- Joe Wingard on [auto-provisioned REST, GraphQL and gRPC](https://www.conf42.com/JavaScript_2021_Joe_Wingard_Autoprovisioned_REST_GraphQL_gRPC) at Conf42 JavaScript 2021.

[Watch Akshay Bhat's talk](https://www.conf42.com/Kube_Native_2023_Akshay_Bhat_graphql_efficiency_flexibility)

[Watch the talk on YouTube](https://youtu.be/X6Gnp5syLJE).

## Watch the talk

[Empowering Kubernetes Workloads with GraphQL: Unleashing Efficiency and Flexibility](https://www.conf42.com/Kube_Native_2023_Akshay_Bhat_graphql_efficiency_flexibility) at Conf42 Kube Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

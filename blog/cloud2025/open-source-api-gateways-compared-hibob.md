# APISIX, Kong, Tyk, KrakenD and Gloo Edge, side by side

Conf42 Blog, 2026-12-05. https://www.conf42.com/blog/cloud2025/open-source-api-gateways-compared-hibob

In short: Roman Rastiehaiev of HiBob at Conf42 Cloud Native 2025 compares five open-source API gateways on plugins, storage, hot reload and speed.

Choosing an API gateway usually starts with a benchmark chart and ends with finding out what the gateway needs to store its config. At Conf42 Cloud Native 2025, Roman Rastiehaiev of HiBob compared five open-source gateways (Apache APISIX, Kong, Tyk, KrakenD and Gloo Edge) on the details that bite later: language, license, storage, plugin model, auth and observability support, hot reload, and raw performance.

It is a comparison talk, and a practical one. Each gateway gets the same checklist, with links to the official docs on the slides, which makes the deck itself a decent reference to keep.

## What a gateway is for

Roman starts with the basics for anyone arriving from a monolith: a gateway is a reverse proxy between clients and backend services that routes on paths, headers, query parameters or identity; handles L7 traffic for REST, gRPC, GraphQL and WebSockets; splits traffic for A/B tests, blue-green and canary releases; caches, compresses and transforms requests; centralises auth (OAuth2, JWT, OpenID Connect, mTLS); and exports metrics, logs and traces. His case for open source is cost, transparency and community speed.

## The checklist, gateway by gateway

The differences that stand out from his walk-through:

- **Apache APISIX** runs on OpenResty (NGINX plus Lua), Apache 2.0, stores config in etcd or files, takes plugins in Lua, Go, Python and WebAssembly, and hot-reloads through its admin API.
- **Kong** is also NGINX and OpenResty, Apache 2.0, runs DB-less or backed by Postgres, ships over 50 built-in plugins and hot-reloads via the admin API.
- **Tyk** is written in Go, licensed under MPL (less permissive than Apache 2.0, he flags), uses Redis for caching, rate limiting and state, and stands out for native GraphQL support.
- **KrakenD** is Go, Apache 2.0 and fully stateless, with no database at all, configured from files or environment variables. The catch he highlights: its hot reload is documented as for development only, not production.
- **Gloo Edge** is built on Envoy, configured declaratively through Kubernetes CRDs or Helm, and aimed squarely at Kubernetes-heavy deployments.

He also notes two feature gaps in KrakenD's open-source edition: no WebSocket support (enterprise only) and no gRPC.

## Who is fastest, and why

Roman ranks them from fastest to slowest based on published vendor benchmarks and other public data, while warning that those benchmarks use different machines and configurations. APISIX comes first thanks to LuaJIT compiling plugins, then KrakenD (pure Go, stateless, built for aggregating API calls), then Tyk, then Gloo Edge, with Kong last because of its plugin execution overhead and Postgres-backed persistence, though he notes DB-less mode helps. The architectural explanations are more useful than the ranking: they tell you which knobs move performance.

## Where gateways are heading

The closing trends: AI features (so far, he observes, mostly plugins that simplify calling LLM providers), the Kubernetes Gateway API replacing Ingress, with Gloo Edge and Kong's ingress controller among early adopters, native GraphQL and gRPC, and API monetisation with metering and developer portals.

## Who should watch

Platform and backend engineers shortlisting a gateway, especially on Kubernetes. If you have already standardised on one, the comparison still shows what you gave up. One note: the abstract mentions Traefik and Envoy, but the talk itself covers the five above, with Envoy appearing as Gloo Edge's foundation.

## Related Conf42 talks

- [Wei Jin (API7) on Apache APISIX Ingress](https://www.conf42.com/Cloud_Native_2022_Wei_Jin_apache_apisix_ingress) at Conf42 Cloud Native 2022.
- [Wenchao Xiang (Kong) on Kong Gateway performance](https://www.conf42.com/DevOps_2024_Wenchao_Xiang_kong_gateway_performance_enhancement) at Conf42 DevOps 2024.
- [Gregorio Palama (Lutech) with a Kubernetes Gateway API 101](https://www.conf42.com/DevOps_2024_Gregorio_Palama_k8s_gateway_api) at Conf42 DevOps 2024.

[Watch Roman Rastiehaiev's talk](https://www.conf42.com/Cloud_Native_2025_Roman_Rastiehaiev_api_gateways_comparison), part of [Conf42 Cloud Native 2025](https://www.conf42.com/cloud2025).

[Watch the talk on YouTube](https://youtu.be/UtCwgo7hVQs).

## Watch the talk

[Navigating the World of API Gateways: A Comparative Analysis of Open Source Solutions](https://www.conf42.com/Cloud_Native_2025_Roman_Rastiehaiev_api_gateways_comparison) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

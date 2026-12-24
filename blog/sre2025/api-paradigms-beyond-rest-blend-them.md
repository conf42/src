# REST is one option among six, and the best designs blend them

Conf42 Blog, 2026-12-02. https://www.conf42.com/blog/sre2025/api-paradigms-beyond-rest-blend-them

In short: Gokul Babu Kuttuva Ganesan of ComTec at Conf42 SRE 2025 compares GraphQL, events, API mesh, serverless, AI-assisted and hypermedia APIs.

REST served enterprise integration well, but it is no longer the automatic answer. That is the opening claim from Gokul Babu Kuttuva Ganesan of ComTec Information Systems at [Conf42 SRE 2025](https://www.conf42.com/sre2025), who lines up six alternatives (GraphQL, event-driven architecture, API mesh, serverless APIs, AI-enhanced APIs and hypermedia APIs) and ends with a simple rule: no single paradigm fits everything, so blend them to match the use case.

It is a short talk, closer to a lightning overview than a workshop. That makes it a quick way to calibrate your own API strategy; just don't expect code.

## What hurts about REST at scale

Kuttuva Ganesan names four pain points that will be familiar to anyone who has maintained a large REST estate. Complex data means multiple endpoints and multiple calls, which slows development and frustrates developers. Responses tend to over-deliver data, which is wasteful for mobile and bandwidth-sensitive clients. Versioning becomes a nightmare as systems scale, with breaking changes rippling out to consumers. And REST wasn't designed for high-throughput, event-heavy environments, which shows under peak load.

## The client asks, the server answers exactly that

GraphQL gets the most attention, and for good reason: the client controls the shape of the response, so a single query returns what is needed and nothing more. Kuttuva Ganesan says some companies have seen 60 to 70 percent less data transferred and faster development cycles, and stresses that the bigger payoff is developer experience and maintainability rather than raw speed.

Event-driven architecture tackles the real-time side. Instead of polling or chaining synchronous calls, services publish events when state changes and consumers process them asynchronously. Loose coupling makes systems more scalable and resilient, especially in microservice estates.

## Tame the point-to-point sprawl

API mesh targets a problem every enterprise architect has drawn on a whiteboard at least once: dozens of teams building their own ad hoc integrations until the diagram looks like spaghetti. A mesh offers a unified gateway that routes, composes, secures and caches across microservices, acting as the orchestrator in the middle.

Serverless APIs scale to demand and disappear when idle, the pay-as-you-go model for compute. The talk quotes significant cost reductions alongside cold-start and warm-response figures; as always with serverless, measure cold starts on your own workload before promising latency to anyone.

## Smarter and self-describing APIs

Two less obvious entries round out the list. AI-enhanced APIs use intent recognition, anomaly detection and predictive caching, so a system starts anticipating what a user will need, not only answering what was asked. And hypermedia APIs, which he admits might seem old school, are self-documenting: they guide clients through resource discovery, which he says reduces breaking changes and makes client-side development more intuitive. It is a nice reminder that HATEOAS was never really dead, just under-marketed.

## Choosing is a strategy decision

The closing framing is the most useful part. Picking an API paradigm is a strategic decision as much as a technical one: look at business goals, data patterns, consumer expectations and scalability needs. His takeaways fit on a sticky note: no single solution fits all, so blend strategies as needed; every model has trade-offs, so evaluate them; start small by finding one pain point, implementing and learning; and tie your architecture to outcomes.

## Who should watch

Integration architects and tech leads deciding whether their next service should be REST, GraphQL or event-first, and anyone who needs a fast primer on the options before a design review. Engineers looking for implementation detail on any single paradigm will want one of the deeper talks below.

## Related Conf42 talks

- [Empowering Kubernetes Workloads with GraphQL](https://www.conf42.com/Kube_Native_2023_Akshay_Bhat_graphql_efficiency_flexibility), Akshay Bhat (Hasura), Conf42 Kube Native 2023
- [gRPC in Python. Build fast scalable APIs for your services](https://www.conf42.com/Python_2023_Aditya_Mattos_grpc_fast_scalable_apis), Aditya Mattos (Kandji), Conf42 Python 2023
- [Navigating the World of API Gateways: A Comparative Analysis of Open Source Solutions](https://www.conf42.com/Cloud_Native_2025_Roman_Rastiehaiev_api_gateways_comparison), Roman Rastiehaiev (HiBob), Conf42 Cloud Native 2025

[Watch Gokul Babu Kuttuva Ganesan's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Gokul_Babu_Kuttuva_Ganesan_beyond_rest_exploring)

[Watch the talk on YouTube](https://youtu.be/j-ox6wDP0kk).

## Watch the talk

[Beyond REST: Exploring Modern API Paradigms for Enhanced Enterprise Integration](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Gokul_Babu_Kuttuva_Ganesan_beyond_rest_exploring) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

# REST outside, GraphQL for the frontend, gRPC between services

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/golang2025/microservices-api-design-rest-graphql-grpc

In short: Himaja Sabbineni of Expedia Group at Conf42 Golang 2025 on service boundaries, resilience patterns, API versioning and security for microservices.

You do not have to pick one API style; most mature systems use three. At Conf42 Golang 2025, Himaja Sabbineni, Senior Software Engineer at Expedia Group, walked through microservices and API design end to end, and her clearest recommendation was a split: REST for public APIs, GraphQL for frontend flexibility and gRPC behind the scenes for speed.

This is a best-practices survey rather than a war story, and it covers a lot of ground quickly. It works well as a checklist for a team about to carve its first services out of a monolith, or as a shared vocabulary for a design review.

## Boundaries come from the business, not the code

Himaja starts with domain-driven design, because the first hard question is where one service ends and the next begins. Bounded contexts are self-contained zones where words mean one thing: *order* in a sales context is not the same thing as *order* in shipping. A ubiquitous language means developers, product managers and stakeholders all say *cart* instead of one saying *basket* and another *checkout payload*. Get that right and you avoid two services doing nearly the same job under slightly different names.

## Independence is a set of concrete rules

Her implementation rules are the classic ones, stated plainly: every service has its own CI/CD pipeline so a team can ship without waiting for another; every service owns its own data store; synchronous calls over REST or gRPC only when an immediate answer is required, and asynchronous messaging through Kafka or RabbitMQ for everything else. Containers and Kubernetes provide portability and self-healing, and every service is instrumented with logs, metrics and traces, because with dozens of moving parts observability is not optional.

## Design for the failure you will definitely get

The resilience section uses memorable analogies. A circuit breaker is the fuse box: after repeated failures it stops calls to a sick service and checks back periodically. A bulkhead is the ship's compartment: isolate CPU, memory and threads so one overloaded part cannot sink everything. Retries with a delay handle network blips, and fallbacks return cached data, a simpler calculation or a friendly message instead of an error page.

## Picking an API style, and versioning it

The REST, GraphQL and gRPC comparison is clear. REST is simple and compatible with everything. GraphQL lets clients ask for exactly what they need, which fixes over-fetching in complex UIs and on mobile where bandwidth matters. gRPC runs on HTTP/2 with protocol buffers, supports bidirectional streaming and strict contracts, and fits high-throughput service-to-service calls.

On versioning, she compares four approaches: URI path versions, which are visible but multiply endpoints; query parameters, which keep paths clean; custom headers, which are tidy but make testing and debugging harder; and content negotiation through the Accept header, which is the most standards-aligned and the most work for clients. Her rule of thumb: version early, and never break clients without warning.

## Documentation, security and speed

The closing sections are practical lists. Documentation: OpenAPI or Swagger as the contract, real request and response examples, documented error codes with what to do about them, and a changelog. Security: TLS 1.2 or higher with HSTS, OAuth 2.0 and OpenID Connect rather than home-grown auth, validated JWTs, role-based access enforced at the gateway, input validation for service calls as well as user input, and rate limits with headers that tell clients when to back off. Performance: HTTP caching with ETag and Cache-Control plus Redis, cursor-based pagination, compressed responses, connection pooling, and queues for anything that does not need to finish inside the request.

## Who should watch

Backend engineers and tech leads moving from a monolith to services, or teams writing their first API guidelines. If you already run a mature service mesh with an API review board, most of this will be familiar, though the versioning comparison is a handy reference to share.

## Related talks

- [Navendu Pottekkat on SRE best practices for API design](https://www.conf42.com/Site_Reliability_Engineering_2022_Navendu_Pottekkat_sre_best_practices_api_design) at Conf42 Site Reliability Engineering 2022.
- [Santosh Nikhil Kumar on API design for fault-tolerant, data-intensive distributed systems](https://www.conf42.com/Python_2024_Santosh_Nikhil_Kumar_api_design_scalable_distributed_systems) at Conf42 Python 2024.
- [Joe Wingard on auto-provisioned REST, GraphQL and gRPC services](https://www.conf42.com/JavaScript_2021_Joe_Wingard_Autoprovisioned_REST_GraphQL_gRPC) at Conf42 JavaScript 2021.

[Watch Himaja Sabbineni's talk](https://www.conf42.com/Golang_2025_Himaja_Sabbineni_microservices_api), part of [Conf42 Golang 2025](https://www.conf42.com/golang2025).

[Watch the talk on YouTube](https://youtu.be/TsNIarMy21M).

## Watch the talk

[Microservices and API Design: Best Practices for Scalable, Agile, and Resilient Systems](https://www.conf42.com/Golang_2025_Himaja_Sabbineni_microservices_api) at Conf42 Golang 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

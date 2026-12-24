# Split the monolith one function at a time, with shadow traffic

Conf42 Blog, 2026-12-08. https://www.conf42.com/blog/devsecops2024/split-the-monolith-one-function-at-a-time

In short: Daniil Koshelev (Tinkoff) at Conf42 DevSecOps 2024 on moving from monolith to microservices by copying one function, comparing outputs, then shifting traffic

Searching a big monolith for usages of a single ID function can return more than 30,000 hits. That screenshot, from a social network codebase Daniil Koshelev worked on, is how his Conf42 DevSecOps 2024 talk explains why teams leave monoliths. Daniil, a Senior Software Engineer at Tinkoff, then shows how to leave without a big-bang rewrite: copy one function into a new service, run both versions side by side, compare the answers, and only then move traffic.

It is a broad survey of the migration (architecture trade-offs, failure design, a long list of challenges) that ends with one concrete worked example. The example is the part to steal.

## When is a monolith the right answer?

Daniil does not sell microservices as a default. A monolith is simpler to develop, easy to deploy and usually fast. It hurts at scale: on the authentication and authorization team he describes, with more than 500 developers shipping into shared release trains, one bad commit failed the whole train and a fix could wait several days to reach production.

Microservices fix the coupling and buy you new bills: more cost, more infrastructure, more SREs, and usually Kubernetes, which he warns is painful for a team that is not ready for it. His list of reasons to stay put is short and honest: low traffic (he mentions two to four RPS), a small application, limited team expertise or limited resources.

## Design for failure, starting with Murphy

The design section is built on Murphy's law and a small order service that writes to a database and sends an email. When the email provider dies, a fallback provider keeps messages flowing. When the database cannot keep up, a cache can still serve the pages where customers read their orders, even if creating new ones fails. And if you write to storage and publish to a queue in one step, use the transactional outbox pattern; for financial or personal data he treats it as mandatory.

Above all of it, he asks you to remember three questions for any high-load system: reliability, scalability and ease of maintenance.

## The hidden cost is people

The challenges list covers the expected ground: database-per-service with change data capture, message queues and circuit breakers, API gateways with OAuth 2.0 and JWTs, centralised logging, distributed tracing with tools like Jaeger and Zipkin, and service meshes such as Istio. The point that sticks is about hiring. Old monolith code is a high entry barrier: even when you find a developer, Daniil said at Conf42 DevSecOps 2024, "it will take more than a year, two years for them to adapt to the code", and people who spend years in low-quality code tend to burn out and leave.

On the authentication migration itself, the bar was strict. With hundreds of thousands of requests per second, the team could not afford to "increase latency even by one or two microseconds", so they used gRPC between services, Kubernetes for horizontal scaling and performance tests to measure the impact.

## How do you move one function out safely?

The worked example is a token management service. In the monolith, a web server passes a session token to a parse-session function that returns the user ID, IP and expiry from the sessions database.

1. Create a token microservice and copy the parse function into it.
2. Send every request to both versions; both read the same sessions database for now.
3. Compare ID, IP and the rest. When they match, gradually shift traffic from the monolith function to the service.
4. If another module also reads the sessions database (worse if caches sit in between), add change data capture: the service publishes changes to a message queue, a consumer in the monolith updates its own store, and the other module reads from that instead.

The result is two decoupled modules, with the rest of the monolith left alone until its turn.

## Who should watch

Engineers planning a first extraction from a large monolith, and anyone who needs a calm argument for not migrating yet. He closes with a reading list: Martin Kleppmann's Designing Data-Intensive Applications, the microservices.io pattern catalogue, Distributed Systems (4th edition) and Nic Jackson's Building Microservices with Go.

## Related Conf42 talks

- Lerna Ekmekcioglu on [moving from monolith to microservices on AWS](https://www.conf42.com/Cloud_Native_2022_Lerna_Ekmekcioglu_monolith_microservices_aws) at Conf42 Cloud Native 2022.
- Hareesh Iyer on [modernising monoliths into microservices](https://www.conf42.com/Cloud_Native_2024_Hareesh_Iyer_modernize_monoliths_microservices) at Conf42 Cloud Native 2024.
- Manik Kashikar on [architecting resilient microservices](https://www.conf42.com/Cloud_Native_2024_Manik_Kashikar_architecting_resilient_microservices) at Conf42 Cloud Native 2024.

[Watch Daniil Koshelev's talk](https://www.conf42.com/DevSecOps_2024_Daniil_Koshelev_monolith_microservices_transitions)

[Watch the talk on YouTube](https://youtu.be/qisIalSZQSk).

## Watch the talk

[From Monolith to Microservices: A Guide to Seamless Transitions](https://www.conf42.com/DevSecOps_2024_Daniil_Koshelev_monolith_microservices_transitions) at Conf42 DevSecOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

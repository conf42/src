# Microservices resilience comes from patterns, tests and a slow migration

Conf42 Blog, 2026-11-30. https://www.conf42.com/blog/sre2025/microservices-resilience-patterns-and-migration

In short: Suresh Kumar Gundala at Conf42 SRE 2025 on circuit breakers, sagas, contract tests and strangling a monolith one service at a time.

In a monolith, one bad component takes the whole shop down. At Conf42 Site Reliability Engineering 2025, Suresh Kumar Gundala, an enterprise architect with more than 17 years designing distributed systems, APIs and micro-UI applications, made the case that microservices buy resilience through fault isolation, and laid out the patterns, testing layers and migration steps that make the isolation real.

It's a broad survey aimed at teams considering or early in a migration. If you've run microservices in production for years, much of it will be familiar; the testing and migration sections are the most useful parts.

## Fault isolation is the resilience argument

Gundala's opening contrast: when a monolith fails, customers lose the entire application; when one microservice fails, only its feature degrades and users keep working with the rest. The core principles follow from that: service independence, modularity around business capabilities (user management, payments, inventory), fault isolation and loose coupling through well-defined APIs. Add decentralised data ownership, independent scaling, a CI/CD pipeline per service and observability per team.

## Four patterns doing the heavy lifting

- **Circuit breaker.** Like its electrical namesake, it stops calls to a failing service and routes them to fallback logic, so one failure doesn't cascade.
- **Saga.** Distributed transactions become a sequence of local transactions with compensating actions if a step fails, which keeps data consistent under high concurrency such as e-commerce peaks.
- **API gateway.** One entry point that handles routing, authentication, rate limiting and protocol translation.
- **Containerisation.** Docker and Kubernetes for consistency across environments and dynamic orchestration.

Each comes with an improvement percentage in the talk. They're presented as industry figures without sources, so the patterns are the takeaway, not the numbers.

## A luxury retailer's monolith

The case study is an anonymised luxury e-commerce retailer whose monolith needed up to six weeks to roll out a feature and had to be duplicated wholesale to scale, running infrastructure utilisation at 87%. After breaking it into services, utilisation dropped to 42% and operational costs fell by 35%, while the site handled peak shopping traffic. The lesson that transfers: scaling a monolith means paying for copies of everything, including the parts that aren't busy.

## Testing is where distributed systems bite

Gundala is candid that testing gets harder: in a monolith you test one thing, in microservices you test many things talking to each other in dynamic ways. His layers:

- **Unit tests** per service, without external dependencies.
- **Integration tests** for protocols, data flows and shared APIs between deployed services.
- **Contract tests** so providers and consumers agree on API behaviour before a deploy breaks someone.
- **Chaos tests** that inject failures to prove the resilience you designed for.

Observability gets the same treatment: metrics per service, distributed tracing to pinpoint the failing hop, centralised logging and proactive alerting.

## Migrate like a strangler fig

The migration advice is the part to keep. Start with decomposition analysis to find bounded contexts inside the monolith. Use the strangler pattern to replace functionality incrementally rather than attempting a big-bang rewrite. Pick a non-critical pilot service so the team learns deployment, management and monitoring on something that can fail safely. Build the supporting ecosystem (infrastructure, tooling, processes) before you need it. He's also direct about the human cost: team restructuring, coordination between services and a real learning curve for engineers used to monoliths.

## Who should watch

Architects and tech leads planning a monolith breakup, and developers who've been told they're "moving to microservices" and want the vocabulary. Teams already deep into service meshes can skip to the testing and migration sections.

## Related Conf42 talks

- Abdul Hameed Mohammed on [microservices at scale at 7-Eleven](https://www.conf42.com/Cloud_Native_2025_Abdul_Hameed_Mohammed_microservices_scalability_innovation).
- Himaja Sabbineni on [microservices and API design best practices](https://www.conf42.com/Golang_2025_Himaja_Sabbineni_microservices_api).
- Roman Rastiehaiev with [a comparison of open source API gateways](https://www.conf42.com/Cloud_Native_2025_Roman_Rastiehaiev_api_gateways_comparison).

[Watch Suresh Kumar Gundala's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Suresh_Kumar_Gundala_enhancing_system_resilience)

[Watch the talk on YouTube](https://youtu.be/nIf8wXzezNE).

## Watch the talk

[Enhancing System Resilience and Efficiency with Microservices: Practical Applications and Real-World Impact](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Suresh_Kumar_Gundala_enhancing_system_resilience) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

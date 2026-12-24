# Pick distributed architecture patterns for fit, then plan to change them

Conf42 Blog, 2026-12-02. https://www.conf42.com/blog/sre2025/distributed-architecture-patterns-pick-for-fit

In short: Ashis Chowdhury of Mastercard at Conf42 SRE 2025 tours microservices, event-driven design, CQRS and service mesh, and the trade-offs each one brings.

Every distributed architecture pattern buys you something and sends you an invoice. At [Conf42 SRE 2025](https://www.conf42.com/sre2025), Ashis Chowdhury, a Mastercard engineer who introduces himself as a data architect with 23 years in data engineering, walks through the patterns most teams reach for (microservices, event-driven architecture, CQRS and service mesh) and keeps returning to one point: choose by fit for the use case, and expect to revisit the choice as the system matures.

This is a survey talk, and a well-organised one. If you have run a few of these patterns in production, treat it as a checklist. If you are newer to distributed design, it is a tidy map of the territory with the downsides printed next to the upsides.

## Centralised is easy until it is the bottleneck

Chowdhury starts with the contrast that motivates everything else. A centralised system keeps data and compute in one place: simple to maintain and secure, but a single server that can choke when too many users arrive, or take everyone down when it fails. A distributed system spreads data and resources across servers, often across physical sites, so it keeps working when a component dies. The price is more points of interaction, which makes it harder to secure and to administer.

He grounds this in familiar names (Netflix, Amazon, Spotify) and in the terminology most of us already use loosely: client-server, three-tier, service-oriented, microservices.

## Every pattern comes with its own bill

The middle of the talk takes the patterns one by one, and the useful part is that each gets its drawbacks named out loud.

Microservices give independent deployment and scaling, but they need careful orchestration and monitoring, testing the whole as a coherent system is hard, data consistency across independent services is a real problem, and all that chatter between services adds latency.

Event-driven architecture decouples producers from consumers through a broker or event bus, using publish-subscribe. Producers don't need to know who listens; consumers don't need to ask. That buys parallel processing and real-time responsiveness, which is why Chowdhury points to financial transactions, fraud detection, IoT, telecoms and patient monitoring as natural fits. The bill: keeping events in order and the system consistent is complex, and debugging and tracing are harder than in other styles.

CQRS (command and query responsibility segregation) splits writes from reads so each side gets its own optimised model. Chowdhury lists independent scaling, read- or write-optimised schemas, tighter security on who can write, and much simpler read queries. Anyone who has stared at a twelve-way join on a shared model will feel that last one. He is careful to say it doesn't fit every scenario; use it where the design allows.

Service mesh moves service-to-service communication into a dedicated layer: sidecar proxies in the data plane, a control plane for routing rules, load-balancing policy and security settings. You get discovery, traffic management, security and observability. You also get performance overhead, operational effort and a steep learning curve.

## Design for failure, and invest in seeing it

The best-practice list will be familiar to SREs: design for failure from the start, prefer stateless components, CI/CD, fault tolerance, load balancing, domain events and chaos engineering. Scaling gets the usual horizontal versus vertical framing, with a push towards stateless designs.

Two points in the closing takeaways stand out. First, continuous refinement: an architecture chosen today will meet better options as the application grows, and the architect should be anticipating challenges three to four years out. Second, the thing he says comes through most strongly across microservices, event-driven systems and cloud deployment is the need to invest in strong monitoring and observability tooling. Patterns you can't observe are patterns you can't operate.

## Who should watch

Engineers moving from a monolith or a central data platform towards services, and anyone who needs a structured refresher before an architecture review. The talk stays at the concept level, with no code or benchmarks, so senior distributed-systems folks may prefer to skim the drawbacks sections and the takeaways.

## Related Conf42 talks

- [An Introduction to Saga Pattern for Distributed Transactions](https://www.conf42.com/Cloud_Native_2023_Dmitry_Khorev_saga_pattern_distributed_transactions), Dmitry Khorev (Mero), Conf42 Cloud Native 2023
- [Demystifying Event-Driven Architectures with Apache Kafka](https://www.conf42.com/Enterprise_Software_2021_Bogdan_Sucaciu_event_driven_architectures_apache_kafka), Bogdan Sucaciu (Deloitte Digital), Conf42 Enterprise Software 2021
- [Advanced API Design for Scalable and Fault-Tolerant Data-Intensive Distributed Systems](https://www.conf42.com/Python_2024_Santosh_Nikhil_Kumar_api_design_scalable_distributed_systems), Santosh Nikhil Kumar (ByteDance), Conf42 Python 2024

[Watch Ashis Chowdhury's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Ashis_Chowdhury_robust_distributed_apps)

[Watch the talk on YouTube](https://youtu.be/2R7PV49Hlmo).

## Watch the talk

[Designing Robust and Scalable Distributed Applications – Architectural Patterns, Challenges, and Best Practices](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Ashis_Chowdhury_robust_distributed_apps) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

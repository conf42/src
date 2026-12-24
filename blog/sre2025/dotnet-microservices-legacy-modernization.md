# Breaking a .NET monolith into services without a rewrite

Conf42 Blog, 2026-12-02. https://www.conf42.com/blog/sre2025/dotnet-microservices-legacy-modernization

In short: Asif Mehboob of Freeport LNG at Conf42 SRE 2025 on moving legacy systems to .NET microservices via bounded contexts, CI/CD and four migration paths.

A monolith is a single long video recording: change one slide and you re-shoot or re-time everything after it. That's the analogy Asif Mehboob, Senior Manager of Software and Business Intelligence Engineering at Freeport LNG, used at Conf42 SRE 2025 to explain why his team moved legacy systems onto modern .NET and microservices, and how to do it without starting from scratch.

It's a structured modernisation talk aimed at teams with an aging .NET estate. Light on code, heavy on sequencing.

## Why the legacy system has to move

Asif's list of legacy pain is the familiar one, delivered from experience: systems that block new features, maintenance costs that keep rising, specialists who get harder and pricier to hire, and missing modern security protections that create compliance and cyber risk. His position is that modernisation is a business necessity, not an IT project.

The video analogy is worth the watch. Record one slide per clip, and fixing slide X means re-recording one clip and re-merging, with no script timings to rewrite. That's fault isolation and independent deployment explained to anyone in the room.

## One platform now

A quick history keeps the .NET part grounded: the Windows-only .NET Framework, then the open-source, cross-platform .NET Core, then the unified platform from .NET 5 onwards, which he puts at .NET 9 at the time of the talk. The upshot is that you can redesign on a modern runtime without abandoning the ecosystem.

At his organisation, the move delivered a development cycle that runs across three shifts, development speed up 67%, and compute efficiency up 40%, by his account.

## Pick the right path per component

Asif lays out four modernisation approaches, in rising order of effort:

- **Rehost** (lift and shift): new infrastructure, same code.
- **Refactor**: better internal structure, same external behaviour.
- **Re-architect**: real structural change that enables new capabilities.
- **Rebuild**: recreate the application with modern technology.

Before choosing, analyse the current system: identify stakeholders, draw architecture and dependency diagrams, and assess technical debt and bottlenecks. Then set business objectives and success metrics, choose a strategy per component, and write a roadmap with stakeholder buy-in.

## Bounded contexts first, then templates

The decomposition steps are practical. Map business domains to bounded contexts with clear edges. Design each service around one business capability. Define integration through APIs and messaging. Then create service templates so every team builds services the same way.

The data layer moves to scalable managed cloud databases, with repositories, ORMs and abstraction layers, eventual consistency where services share data, and encryption plus strict access control. Delivery runs through a CI/CD pipeline with automated builds and unit tests, containers, Kubernetes for orchestration, and release gates with monitoring. On the code side he points to SOLID, the repository and unit-of-work patterns, factory methods and dependency injection.

He's honest about the costs: skill gaps and a learning curve, resource balancing during the transition, and the difficulty of troubleshooting across distributed services. His advice from doing it recently: start with small pilots, train the team, embed security at every stage, and invest in observability early.

## Who should watch

Engineering managers and architects planning a .NET modernisation, especially if they need the vocabulary to pitch it upward. Engineers already deep into microservices will find the patterns familiar.

## Related Conf42 talks

- [Hamida Rebai on architecting .NET microservices in a Docker ecosystem](https://www.conf42.com/DevOps_2023_Hamida_Rebai_net_microservices_docker_ecosystem).
- [Hareesh Iyer on transforming monoliths to microservices in a phased approach](https://www.conf42.com/Cloud_Native_2024_Hareesh_Iyer_modernize_monoliths_microservices).
- [Asif Mehboob on choosing between microservices and a monolith](https://www.conf42.com/Machine_Learning_2025_Asif_Mehboob_monolith_architecture_scalability), his companion talk on when not to split.

[Watch Asif Mehboob's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Asif_Mehboob_revolutionizing_legacy_systems) from [Conf42 SRE 2025](https://www.conf42.com/sre2025).

[Watch the talk on YouTube](https://youtu.be/xJ7vgX4R8yI).

## Watch the talk

[Revolutionizing Legacy Systems with .NET and Microservices: Enhancing Scalability and Agility](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Asif_Mehboob_revolutionizing_legacy_systems) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

# If your platform only serves runtimes, you have rebuilt the ops wall

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/platform2024/platforms-are-more-than-infrastructure

In short: Graziano Casto (Mia-Platform) at Conf42 Platform Engineering 2024 on why platforms must also serve data, APIs and composable business logic

Platform engineering was supposed to tear down the wall between developers and operations, and a platform that only orchestrates infrastructure risks putting up a new one. At Conf42 Platform Engineering 2024, Graziano Casto, Developer Relations Engineer at Mia-Platform, argues that a modern internal developer platform has to treat data, APIs and reusable business logic as first-class building blocks next to clusters and pipelines.

He is clear that the infrastructure-centred view is not wrong, only incomplete. The talk extends it.

## Why do we need platforms at all?

Casto opens with a deliberately provocative line: "Platform engineering is the natural evolution of DevOps." Not a replacement. DevOps is alive and well, and platform engineering industrialises its practices so more teams can use them.

The reason is cognitive load. When Werner Vogels coined "you build it, you run it" at Amazon in 2006, developers ran virtual machines. Today the CNCF map of cloud native tooling counts 119 projects and more than 1,800 code repositories, by his figures. His hiking analogy captures it: a straight trail with the odd fork is a walk, a junction with a hundred paths is how you get lost. Platform engineering, in a Gartner phrase he quotes, shifts that burden from the platform's users onto the platform.

His supermarket version of the same idea: with a platform, you know what you need, take it off the shelf and use the self-checkout. Without one, you know exactly what you need and still queue for someone else to let you pay.

## Creators, composers and curators

The most useful part of the talk is a vocabulary for who does what on a platform:

- **Creators** build things from scratch, such as infrastructure, pipelines and libraries, which become building blocks. They are often the early adopters of new tools.
- **Composers** combine those blocks into digital products. Today's composition becomes tomorrow's building block, so composers turn into creators.
- **Curators** make the cooperation work by providing tools, publishing building blocks and sharing practices. They are the platform engineers.

His analogy is a woodworking shop. The curators keep the tools working and bring in new ones; one carpenter makes a drawer; another uses drawers to build a chest of drawers, which someone else builds into a kitchen. In software, a building block might be a fully configured Kubernetes cluster, a Crossplane CRD, a Kafka topic, a payments API or a whole application, and the shop's facilities are a catalogue, monitoring and log tooling. Casto calls the result a circular economy of software: resources keep getting reused and repurposed.

## The usual anatomy, and what it leaves out

The common picture, close to the CNCF platforms white paper he recommends, puts the platform between product teams and their dependencies: interfaces (web UI, APIs, CLI), a control plane orchestrating everything, and integrations that give developers on-demand environments and pre-built pipelines, tracing, secrets management and testing tools. Cloud engineers automate the infrastructure providers, developers build products, platform engineers own the golden paths, docs and platform-as-a-product work.

The gap is everything a product needs besides a runtime: data, ML, APIs, security and privacy. Leave those out, he warns, and "We run the risk of creating the new barriers between platform engineers and developers similar to the barriers that exist in the past between operations and developers," Graziano Casto said at Conf42 Platform Engineering 2024.

## Composability and data join the platform

His extended platform adds two layers. Composability: API gateways and portals that make applications reachable and documented, orchestrators that handle sagas in a standard way, micro-frontends, and an internal marketplace of building blocks. Data: a data catalogue for discoverability, a control plane that watches data flows from source to destination in real time and can stop, resume and analyse them, and an approach to building a data fabric inside the platform.

On AI, his angle is the interface rather than the workload: a conversational assistant that knows your data models and their lineage, the pipelines, the golden paths and the marketplace, and can tell you how other teams integrated a block. Troubleshooting a production issue or running a proof of concept with that context, he suggests, would look very different.

## Who should watch

Platform teams whose roadmap is all clusters and pipelines, and data or API teams wondering where they fit in the platform conversation. Casto works for a vendor of a platform builder and says so; the talk itself stays conceptual, and he credits his CTO with first formulating the ideas, which were also taken to the CNCF platforms working group.

## Related Conf42 talks

- Cansu Kavili Ornek and Val Yonchev on [team topologies applied to platform engineering](https://www.conf42.com/Platform_Engineering_2024_Cansu_Kavili_Ornek_Val_Yonchev_topologies_principles_engineering), also at Conf42 Platform Engineering 2024.
- Marina Burkhardt and Martin Sakowski on [the future of platform engineering](https://www.conf42.com/Platform_Engineering_2024_Marina_Burkhardt_Martin_Sakowski_future_platform_engineering), also at Conf42 Platform Engineering 2024.
- Robert Kelly on [why platforms must be small, regardless of their size](https://www.conf42.com/Platform_Engineering_2024_Robert_Kelly_size_small_platforms), also at Conf42 Platform Engineering 2024.

[Watch Graziano Casto's talk](https://www.conf42.com/Platform_Engineering_2024_Graziano_Casto_infrastructure_engineering_truths)

[Watch the talk on YouTube](https://youtu.be/4J-y5G7U4ns).

## Watch the talk

[Platform Engineering Untold Truths: Is It Just an Infrastructure Matter?](https://www.conf42.com/Platform_Engineering_2024_Graziano_Casto_infrastructure_engineering_truths) at Conf42 Platform Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

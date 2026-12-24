# Start with a modular monolith, extract microservices on purpose

Conf42 Blog, 2026-11-29. https://www.conf42.com/blog/ml2025/monolith-or-microservices-decision-framework

In short: Freeport's Asif Mehboob weighs monoliths against microservices on latency, failure modes, cost and team size at Conf42 Machine Learning 2025.

The architecture you pick on day one is the one you will still be explaining in year five, because switching later usually means a rebuild. At Conf42 Machine Learning 2025, Asif Mehboob, Senior Manager of Software and Business Intelligence Engineering at Freeport, laid out the trade-offs between monoliths and microservices and landed on a pragmatic default: a modular monolith first, with services extracted where the business actually needs them.

Mehboob opens by admitting this decision has kept him up at night more than once, which is the most relatable sentence in any architecture talk.

## Two shapes, plainly defined

A monolith is one codebase, deployed as one unit, with tightly coupled components sharing memory and a database, calling each other through direct function calls on a single technology stack. Microservices split the application into small independent services, each owning one business capability and its own database, talking through well-defined APIs, deployable and scalable on their own, and free to use different languages. He sums microservices up as service-oriented architecture done right.

## Network calls are the bill you pay for independence

The performance section puts numbers on what everyone hand-waves. An internal function call in a monolith takes around a millisecond. An API call between microservices takes 50 to 100 milliseconds, and service-to-service communication adds five to ten times the processing overhead because of serialisation and network cost. If a user request fans out across several services, those numbers stack. Designing microservices without budgeting for that latency is how teams end up with a slower system that is also harder to debug.

## Failures stay local, if you design for it

The other side of the ledger is resilience. In a monolith, one critical bug can take the whole application down, because it is one unit. In a microservices system, failures can stay isolated and the system can degrade gracefully, using patterns such as circuit breakers and fallbacks. The same logic applies to scaling: a monolith scales as a single heavy block even when one component is the bottleneck, while microservices scale the hot path only.

## Cost depends on which year you are looking at

Mehboob compares relative costs category by category. Microservices cost more for initial development, infrastructure and team onboarding. They cost less for maintenance and much less for scaling. Updates follow the same pattern: changing a monolith means modifying the shared codebase, retesting the whole application and redeploying everything, while a microservice can be tested against its own integration points and shipped alone. Monoliths are faster to deliver at the start; microservices sustain feature delivery later, at the price of more coordination and distributed systems knowledge.

## Four questions decide it

His decision framework is short enough to put on a whiteboard:

1. **Complexity**: simple applications suit a monolith; complex domains with distinct bounded contexts suit microservices.
2. **Scale**: high-volume or variable workloads benefit from targeted scaling.
3. **Team structure**: large, distributed teams work better with service ownership boundaries.
4. **Growth trajectory**: map the next three to five years, not the next sprint.

Monoliths fit small applications, early-stage startups that need to validate the idea before perfecting the infrastructure, and teams with tight budgets. Microservices fit large enterprises with many teams, high-traffic apps and organisations that need independent releases. The Netflix example illustrates the path: a monolithic Java application, a database corruption that caused a multi-day outage, and a gradual decomposition into more than 700 microservices.

His conclusion is the useful one. Be pragmatic rather than dogmatic, start with a modular monolith, and extract services strategically instead of following the fashion of the day.

## Who should watch

Tech leads and architects about to start a new system, and teams arguing about whether to split an existing one. It is an overview without code, and a good shared reference before an architecture review.

## Related Conf42 talks

- Victor Lyuboslavsky on [modularising a 10-year monolith](https://www.conf42.com/Golang_2026_Victor_Lyuboslavsky_modularizing_year_monolith), the people and pain included.
- Maksim Zemskov on [scaling an application without microfrontends](https://www.conf42.com/JavaScript_2023_Maksim_Zemskov_glorious_monolith_scaling_application_microfrontends).
- Rajani Jayantha on [a platform engineering decision framework for microservices versus monolith](https://www.conf42.com/Platform_Engineering_2025_Rajani_Jayantha_monolith_microservices_decision).

[Watch Asif Mehboob's talk](https://www.conf42.com/Machine_Learning_2025_Asif_Mehboob_monolith_architecture_scalability)

[Watch the talk on YouTube](https://youtu.be/c2f7oWwWTqE).

## Watch the talk

[Choosing the Right Architecture: Microservices vs. Monolith for Scalability and Efficiency](https://www.conf42.com/Machine_Learning_2025_Asif_Mehboob_monolith_architecture_scalability) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

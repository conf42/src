# Migrate a monolith one bounded context at a time, not in a big bang

Conf42 Blog, 2026-11-30. https://www.conf42.com/blog/sre2025/migrate-monoliths-one-bounded-context-at-a-time

In short: Amlan Ghosh at Conf42 SRE 2025 lays out a four-phase, event-sourced path from monolith to event-driven microservices with zero-downtime traffic shifting.

The riskiest moment in a monolith migration is the cutover weekend, so Amlan Ghosh's answer is to never have one. At Conf42 SRE 2025, Ghosh, an architect with over two decades of modernization work, walked through a framework for moving from a monolith to event-driven microservices in small, reversible steps, with event sourcing as the safety net.

He opens with the reasons migrations hurt. In his figures, 68% of enterprises name stability as their main migration worry, 43% of migrations fail on the first attempt because of thin architecture planning, and 37% run over budget. The fix he proposes is less about new technology and more about order of operations.

## Draw the boundaries before you cut

The framework starts with domain-driven design. Bounded contexts give each future service a clear edge around one piece of business logic, and a ubiquitous language keeps developers and domain experts talking about the same thing. Ghosh recommends context mapping and event storming sessions with the domain experts to find the subdomains and the events that flow between them. If you skip this, you tend to rebuild the monolith as a set of services that all call each other, which is the same ball of mud with more network hops.

## The event log is your undo button

Event sourcing carries most of the reliability argument. Every state change is captured as an immutable, timestamped event in an append-only log, and that log becomes the system's source of truth. Current state is rebuilt by replaying the stream, and projections build read models from the same events. For an SRE that means debugging by replay, audit trails for compliance, and a way to recover from a bad deploy by reconstructing state at a known point. Ghosh names Apache Kafka, EventStore and the Axon Framework as the usual tools.

His schema rules are practical: put an explicit version in the event metadata, name events in the domain's language, carry creation timestamps and causal metadata, and make each event self-contained so consumers do not need to call back for context.

## Run old and new side by side

The case study is a Fortune 500 retailer, migrated in four phases:

1. **Assessment**: model the domains and identify service boundaries.
2. **Event schema design**: the team defined 47 distinct event types plus a versioning strategy.
3. **Parallel run**: build the microservices alongside the legacy monolith, which stays in service.
4. **Progressive migration**: shift traffic incrementally, which he reports was done with zero downtime.

He contrasts this with the traditional approach: a big-bang cutover, an extended downtime window, a migrated monolithic database, manual verification and limited rollback. The event-driven route instead uses event-based data synchronisation, automated canary analysis and instant rollback.

## Patterns that keep the new system standing

Once services exist, the usual resilience kit applies: circuit breakers that fail fast when a dependency is unhealthy, bulkheads with separate resource and thread pools, and retries with exponential backoff, jitter and dead letter queues. Monitoring ties it together with correlation IDs across services, alerts on SLO violations, distributed tracing and telemetry in every event flow.

## Who should watch

Architects and SREs staring at a monolith migration plan who want a checklist for sequencing it. This is a framework talk at the slide level: you get the phases, patterns and a case study summary, not code or Kafka configuration. If you already run event sourcing in production, the roadmap at the end (domain analysis, event storming, schema design, infrastructure, then one bounded context at a time) is a good sanity check for your own plan.

## Related Conf42 talks

- Hareesh Iyer on [modernizing monoliths into microservices](https://www.conf42.com/Cloud_Native_2024_Hareesh_Iyer_modernize_monoliths_microservices) at Conf42 Cloud Native 2024.
- James Eastham on [building an event-driven system](https://www.conf42.com/Cloud_Native_2024_James_Eastham_event_driven_system).
- Bogdan Sucaciu on [event-driven architectures with Apache Kafka](https://www.conf42.com/Enterprise_Software_2021_Bogdan_Sucaciu_event_driven_architectures_apache_kafka).

[Watch Amlan Ghosh's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Amlan_Ghosh_resilient_design_data)

[Watch the talk on YouTube](https://youtu.be/3lE2cpiBeDM).

## Watch the talk

[Resilient by Design: Data-Driven Migration from Monoliths to Event-Driven Microservices](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Amlan_Ghosh_resilient_design_data) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

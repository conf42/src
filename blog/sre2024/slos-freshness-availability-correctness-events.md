# Uptime is the wrong SLO for event-driven systems

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/sre2024/slos-freshness-availability-correctness-events

In short: Ricardo Castro (FanDuel) at Conf42 SRE 2024 on SLOs for event-driven systems built on freshness, availability and correctness, checked by synthetics

In an event-driven system every service can be up while the data is late, missing or wrong. At Conf42 SRE 2024, Ricardo Castro, Principal Engineer, SRE at FanDuel, proposed three SLO dimensions for event-based architectures (freshness, availability and correctness) and synthetic monitoring as the way to measure the ones you cannot observe directly.

It is a short, high-level talk; Castro says outright that the implementation details are for later talks. What it gives you is a clean mental model for SLOs on asynchronous flows.

## Freshness: how old is this event when it arrives?

Think of a stock trading system with delayed price updates, or a self-driving car reading a stale sensor. Ricardo Castro said at Conf42 SRE 2024 that "Freshness is measured by the time an event creation takes to be consumed." Real time is relative: the acceptable threshold depends on the use case.

With two services exchanging events, freshness is the time from service one to service two, self-reported by the consumer as a histogram. When one event triggers a cascade of others, you measure the same way at several points, each with its own threshold.

## Availability: did the event actually get there?

Uptime does not cut it here. In his words, "Availability is not just about if a system is online or offline, it centers on whether core functionality is accessible within acceptable time frames." A consumer can fail and processing can slow while every component reports healthy.

In the two-service case, availability means the event emitted by service one arrived at service two, which is easy to check. In a cascade, it has to be measured at several points, and doing that online may not be feasible. His answer is synthetic monitoring: "Think of it as using a robot to continuously test your system like a real event would." Scheduled synthetic events give predictable, controlled tests; real user monitoring gives messier truth. He recommends both together.

## Correctness: garbage in, garbage out, at scale

An event can arrive on time and still be wrong. A bad sensor reading or an invalid transaction propagates silently and can end in inaccurate reports or irreversible actions. Correctness means the event reached service two in the right format, and, in a cascade, that correlated but different downstream events are right too.

Synthetic tests help again, because they can assert on outputs, not just responses: send specific event data and check that the calculation came out right or the database update actually happened. The catch is overhead. Validation costs latency, so the rigour has to be balanced against the system's speed requirements.

## SLOs are a conversation, not a number

He closes on process. Start with the most impactful metric for each of the three dimensions and refine it over time so it tracks real user experience and business goals, in close dialogue between engineers and the people who understand what the system is for.

## Who should watch

Engineers running Kafka-style pipelines or event-driven microservices who have SLOs on their HTTP endpoints and nothing on their queues. It is a short overview, so pair it with something hands-on.

## Related Conf42 talks

- Ricardo Castro's earlier talk on [alerting on SLOs and error budget policies](https://www.conf42.com/Site_Reliability_Engineering_2022_Ricardo_Castro_alerting_slos_error_budget_policies) at Conf42 SRE 2022.
- Henrik Rexed on [observability for event-driven systems with OpenTelemetry](https://www.conf42.com/Observability_2023_Henrik_Rexed_event_driven_observability_opentelemetry) at Conf42 Observability 2023.
- James Eastham on [building an event-driven system](https://www.conf42.com/Cloud_Native_2024_James_Eastham_event_driven_system) at Conf42 Cloud Native 2024.

[Watch Ricardo Castro's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Ricardo_Castro_slos_eventbased_navigating)

[Watch the talk on YouTube](https://youtu.be/Y54wK5rZufw).

## Watch the talk

[SLOs for Event-Based Systems: Navigating the Triad of Availability, Freshness, and Correctness](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Ricardo_Castro_slos_eventbased_navigating) at Conf42 Site Reliability Engineering (SRE) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

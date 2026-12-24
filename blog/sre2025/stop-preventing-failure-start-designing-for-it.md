# Stop chasing zero failures and design systems that absorb them

Conf42 Blog, 2026-12-01. https://www.conf42.com/blog/sre2025/stop-preventing-failure-start-designing-for-it

In short: AWS senior engineer Sai Sahiti Nemalikanti at Conf42 SRE 2025 on designing for failure with redundancy, bulkheads, circuit breakers and graceful degradation.

Picture tax day, the last hour before the deadline, and the service that files returns drops off the map. Sai Sahiti Nemalikanti, senior software engineer at AWS, used that scenario at [Conf42 Site Reliability Engineering 2025](https://www.conf42.com/sre2025) to argue that preventing every failure is a losing battle, and that the reliable move is to assume parts will break and design so the blast radius stays small: redundancy, isolation, circuit breakers, careful timeouts and retries, and graceful degradation, all watched by real monitoring.

It is a short, focused primer, around ten minutes of content by the speaker's own estimate. If you're new to resilience patterns, it's a clean first pass; if you've read the classics, it's a crisp refresher you can hand to a junior engineer.

## The last nine costs the most

Nemalikanti's first argument is economic. Chasing 100% uptime by prevention alone gives diminishing returns, with each step becoming exponentially harder, more complex and more expensive. Her second is about consequences: in an unprepared system a small glitch cascades, domino-style, into a full outage with a long tail of customer impact.

Designing for failure flips the goal. Systems should withstand turbulence without collapsing, degrade functionality rather than stop, and recover quickly. She is careful to say this doesn't mean giving up on stability; it means getting real reliability by planning for imperfection.

## Five patterns that do most of the work

**Redundancy.** No single point of failure for critical components. Run multiple instances of services, databases and load balancers, ideally across availability zones, so traffic can move when one instance dies.

**Isolation.** The bulkhead analogy: a flooded compartment shouldn't sink the ship. A failing user profile service should not take down payment processing. Separate resource pools, microservice boundaries and queue-based communication are the tools she names.

**Circuit breakers.** Hammering a service that is already struggling makes it worse for everyone and can make it unrecoverable. Once failures pass a threshold the breaker trips, callers get an immediate error or fallback, the struggling service gets room to recover, and a few trial requests later decide whether to close the circuit again.

**Timeouts and retries.** Never wait indefinitely. Use aggressive timeouts, and retry only with exponential backoff and a limited count, or you build your own retry storm and turn one problem into two.

**Graceful degradation.** Partial service beats none. Her example is a news site where the related-articles widget can fail without stopping anyone from reading the main story, which works only if core and non-core features were separated at design time.

## You still have to see it

Monitoring and observability sit underneath all five. Logs, metrics and failure detection tell you the impact, help you find the root cause, and, the part teams forget, verify that the resilience mechanisms behave as intended. A circuit breaker you can't observe is a guess with a config file.

## A habit, not a library

The closing section is about culture. Developers, testers, operations and SREs should keep asking the same question: "what happens if this part that I'm working on fails?" Chaos engineering is how you check the answer, by injecting controlled failures to find weaknesses before real outages do.

Her suggested starting point is pleasantly small: pick one critical component, analyse its failure modes, add one resilience pattern, then test it by injecting failure. Repeat until the muscle is built.

## Who should watch

Engineers early in their distributed systems career, teams writing their first resilience guidelines, and anyone who needs a short, well-ordered explainer to share in a design review. Experienced SREs will find no surprises, though the ordering makes a good checklist.

## Related Conf42 talks

- [Graceful degradation: keeping the lights on when everything goes wrong](https://www.conf42.com/Chaos_Engineering_2023_Tanveer_Gill_graceful_degradation_everything_goes_wrong), Tanveer Gill (FluxNinja), Conf42 Chaos Engineering 2023
- [Architecting for resilience: strategies for fault-tolerant systems](https://www.conf42.com/DevOps_2024_Maria_Rogova_faulttolerant_systems), Maria Rogova (Meta), Conf42 DevOps 2024
- [Designing for failure: strategies to build resilient, always-on services](https://www.conf42.com/DevSecOps_2024_Abhishek_Vajarekar_resilient_alwayson_services), Abhishek Vajarekar, Conf42 DevSecOps 2024

[Watch Sai Sahiti Nemalikanti's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Sai_Sahiti_Nemalikanti_designing_failure_using)

[Watch the talk on YouTube](https://youtu.be/kjpqRKTi0dg).

## Watch the talk

[Designing for Failure using AWS: Resilient System Architectures](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Sai_Sahiti_Nemalikanti_designing_failure_using) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

# Design your outages like a dimmer, not a light switch

Conf42 Blog, 2026-12-08. https://www.conf42.com/blog/devsecops2024/degrade-like-a-dimmer-not-a-switch

In short: Abhishek Vajarekar at Conf42 DevSecOps 2024 on designing for failure, from failover and fail-open choices to graceful shutdown and circuit breakers

It's Black Friday, and the payment component goes down. Does the whole store go with it, or do shoppers keep browsing while payments retry in the background? At Conf42 DevSecOps 2024, Abhishek Vajarekar, Software Development Manager, works through the seven patterns that decide which of those two headlines you get: redundancy, failover, graceful degradation, graceful shutdown, chaos engineering, circuit breakers and automated recovery.

His starting point: "The question is not if your system will fail, but when, how, and what happens next." The talk is a well-organised survey rather than one company's war story, with each pattern paired with the trap that comes with it.

## Redundancy and failover, the expensive basics

Redundancy comes in three layers: infrastructure (multiple data centres or availability zones), data (replication, synchronous for consistency-critical writes, asynchronous where a little lag is acceptable) and service (several instances behind a load balancer with health checks). It costs money, and he is frank that the job is matching it to risk tolerance, for example hot backups for systems that must take over instantly and cheaper cold backups for those that can wait.

Failover is the switch to those backups. Automatic failover, such as promoting a database replica when the primary dies, is fast but needs careful configuration and testing. Manual failover gives control but is slower and error-prone under pressure. DNS failover can be either, and he flags its catch: propagation delays, which you reduce with low TTLs. Other traps on his list: data inconsistency during the switch, false positives that fail over a healthy primary, and failover paths nobody has tested.

## Fail open or fail closed?

This is the most useful section. Abhishek Vajarekar said at Conf42 DevSecOps 2024: "Think of it as a dimmer switch rather than an on off button." Graceful degradation keeps core functions running and turns off the extras: a streaming service drops to standard definition, a shop shows the catalogue without personalised recommendations.

Then the decision every component needs before the incident, not during it. Fail open, and the system carries on degraded: a ride-sharing app keeps booking rides with default or cached prices when the pricing engine is down. Fail closed, and the system stops: a bank halts payments when fraud detection fails. Non-critical features should usually fail open, sensitive ones closed. He adds that users accept limits when you tell them clearly what is broken and what still works, and that degraded modes need their own testing because they are rarely exercised.

## Shutting down without dropping anything

Graceful shutdown gets more attention than usual here. The techniques are connection draining (finish active requests, refuse new ones), health check signalling (in Kubernetes, fail the readiness probe so the load balancer stops sending traffic to the pod), state persistence (a messaging service writes unsent messages to a queue before exiting), and timeouts and grace periods set from real request durations. His payment example shows why: a sloppy shutdown can charge customers twice, or not at all.

## Chaos engineering and circuit breakers

Chaos engineering is the fire drill: inject failures on purpose (terminate services, partition the network, exhaust CPU or memory) in controlled experiments, and measure mean time to recovery, error rate and user impact. Start in staging or on non-critical components, limit the blast radius in production, invest in observability first, and use tools such as Chaos Mesh to scale it.

Circuit breakers stop one slow dependency from taking everything down. Closed lets traffic through while counting failures; open blocks calls after a threshold; half-open lets a few test requests through after a cooldown. His practical notes: set thresholds from historical data, use rolling windows so a short spike doesn't trip the breaker, pair breakers with retries and exponential backoff, and always have a fallback, because a breaker with no fallback leaves users with nothing.

## Letting the system heal itself

Automated recovery covers autoscaling (which also replaces unhealthy instances), self-healing through Kubernetes liveness and readiness probes, and automatic rollback when a release pushes error rates up. Two failure modes to design against: health checks so sensitive they restart healthy pods, and recovery loops that restart the same component forever. Check whether the service actually processes requests rather than just CPU, and limit restarts before escalating to a human.

## Who should watch?

Engineers who want a single, structured checklist of resilience patterns, and leads preparing a design review. Seasoned SREs will know the patterns; the fail-open versus fail-closed framing and the shutdown section are the ones to share with the team.

## Related Conf42 talks

- Tanveer Gill on [graceful degradation when everything goes wrong](https://www.conf42.com/Chaos_Engineering_2023_Tanveer_Gill_graceful_degradation_everything_goes_wrong) at Conf42 Chaos Engineering 2023.
- Ryan Guest on [cloud architecture that embraces failover](https://www.conf42.com/Chaos_Engineering_2021_Ryan_Guest_cloud_architecture_embracing_failover) at Conf42 Chaos Engineering 2021.
- Adrian Hornsby on [getting started with chaos engineering](https://www.conf42.com/Chaos_Engineering_2020_Adrian_Hornsby_getting_out_of_the_starting_blocks) at Conf42 Chaos Engineering 2020.

[Watch Abhishek Vajarekar's talk](https://www.conf42.com/DevSecOps_2024_Abhishek_Vajarekar_resilient_alwayson_services)

[Watch the talk on YouTube](https://youtu.be/nZwCpAAbHdc).

## Watch the talk

[Designing for Failure: Strategies to Build Resilient, Always-On Services](https://www.conf42.com/DevSecOps_2024_Abhishek_Vajarekar_resilient_alwayson_services) at Conf42 DevSecOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

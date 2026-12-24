# Your developer portal knows the plan, not what production did

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/platform2024/idp-needs-runtime-topology

In short: Amir Krayden (Senser) at Conf42 Platform Engineering 2024 on feeding real-time runtime topology back into the IDP so platform and SRE share one view

An internal developer portal is a beautifully maintained record of intent: the schema, the service catalog, the requests and limits someone typed in. Production rarely reads it. At Conf42 Platform Engineering 2024, Amir Krayden, co-founder and CEO of Senser, argues that the missing half of every IDP is the runtime, and that a continuously discovered, real-time topology is the shared language that closes the loop between platform engineers and SREs.

Senser is an AIOps company built on eBPF and machine learning, and the talk includes views from its product. The argument, though, stands without it, and the closing advice is tool-agnostic.

## What does the IDP miss?

Krayden's list is specific. Resources behave differently at runtime than their requests and limits suggest, because the node has its own ideas about what it can give. APIs and the interactions between services are hard to model statically. Third-party dependencies, from public APIs to payment gateways, often never make it into the schema at all. And runtime misconfiguration happens, such as someone changing the cloud console directly and bypassing the IDP, leaving it confidently describing a world that no longer exists.

The reason this is hard is structural. Static configuration is a tree you can traverse. "The runtime environment is a live, moving, changing graph," Krayden said at Conf42 Platform Engineering 2024, fed by infrastructure events, application behaviour and the deployment pipeline all at once.

## Security already solved this once

The best part of the talk is the analogy. Application security went through the same split: a static catalog (vulnerabilities, open-source components, secrets, auth and encryption frameworks) on one side, and the runtime questions on the other. Is it actually deployed? Is it internet-exposed? Is it behind a WAF? Is it misconfigured at runtime?

Joining those two views is what made shift-left workable. It gave an accurate attack surface, let teams prioritise real risk instead of drowning in every CVE, and allowed guardrails to move earlier in the SDLC. Krayden's claim is that platform engineering needs the same join, and the runtime half comes from topology.

## Three places runtime context pays off

He structures the payoff around three use cases:

- **Anticipating reliability impact.** Topology turns tribal knowledge about past deployments into data points: which services were affected, what happened to downstream SLOs and SLAs, and what a service really costs to spin up in CPU and memory. His example is a service deployed for high-volume transactions that, at peak hours, overloads memory and takes down downstream services like a customer account dashboard and transaction confirmations.
- **Verifying deployments in real time.** IDP guardrails such as memory, CPU, latency and bandwidth limits are usually set during development, often on intuition. Runtime data shows whether they are too low or too high and flags deviations, such as a new service suddenly burning excessive CPU, with the context of who is talking to whom.
- **Investigating issues.** The service catalog is a fine starting point for root cause analysis, but it only extends through provisioning and orchestration. Matching it against the runtime catalog is how a team finds out whether a degrading service is its own fault or a third party's.

## Pitfalls and a sane way to start

The pitfalls are honest. Closing the loop is a first step, and maintaining it needs real resourcing. Runtime context must be complete across resources, APIs and third parties, which costs both time and tooling; eBPF-based auto-discovery reduces the toil of wiring a million dashboards. And a static snapshot of topology is just documentation with better graphics: it must be discovered and updated continuously.

To get started: build the topology (observability tools help but need extensive configuration; some platforms auto-discover with eBPF), integrate it with the IDP through the observability and incident integrations most portals already have, prioritise quick wins such as real-time deployment verification on your most failure-prone services, then scale step by step to prove value internally.

## Who should watch

Platform teams whose IDP is drifting from reality, and SREs tired of being the only people who know what production looks like. Expect a conceptual talk with some product screens, not a build-it-yourself tutorial.

## Related Conf42 talks

- Neel Shah on [the importance of observability in platform engineering](https://www.conf42.com/Platform_Engineering_2024_Neel_Shah_observability_platform_engineering), the same event.
- Justin Reock on [DevOps, 12-factor and platform engineering](https://www.conf42.com/Platform_Engineering_2024_Justin_Reock_devops_12factor_engineering).
- Siddhartha Khare on [the road ahead for Istio observability](https://www.conf42.com/Platform_Engineering_2024_Siddhartha_Khare_istio_observability_road).

[Watch Amir Krayden's talk](https://www.conf42.com/Platform_Engineering_2024_Amir_Krayden_topology_engineering_sre)

[Watch the talk on YouTube](https://youtu.be/c4r9d8RLOXg?si=8N14eUwGsebbRu4P).

## Watch the talk

[Bridging the Gap: Real-Time Topology as the Connective Tissue Between Platform Engineering and SRE](https://www.conf42.com/Platform_Engineering_2024_Amir_Krayden_topology_engineering_sre) at Conf42 Platform Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

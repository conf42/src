# A pod delete, three resilience probes and a score of 75

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/ce2024/resilience-probes-score-a-pod-delete

In short: Neelanjan Manna and Sayan Mondal (Harness) at Conf42 Chaos Engineering 2024 on resilience probes that check a chaos experiment's impact for you

Injecting a fault is the easy half of chaos engineering; deciding automatically whether the system survived it is the hard half. Neelanjan Manna, Software Engineer at Harness, and Sayan Mondal, Senior Software Engineer at Harness, both LitmusChaos maintainers, used their [Conf42 Chaos Engineering 2024 talk](https://www.conf42.com/Chaos_Engineering_2024_Neelanjan_Manna_Sayan_Mondal_chaos_validation_resilience_probes) to show resilience probes: reusable checks you attach to any fault, which turn a chaos run into pass, fail and a resilience score.

It is a product talk, demoed in Harness Chaos Engineering, but Sayan points out the same probe features exist in open source LitmusChaos.

## Why measuring impact is the bottleneck

Neelanjan opens with the cost of downtime: Slack's SLA payouts, a smoke-triggered power shutdown in a Wells Fargo data center, and British Airways stranding 75,000 passengers. His point is that cloud-native apps sit on a stack of dependencies, cloud services, Kubernetes and platform, and ship weekly or faster into many environments, so nobody can predict every failure. Running chaos in CI/CD at that pace only works if you can measure the impact of each fault automatically.

He is also clear about ownership. "Chaos engineering is a culture oriented approach which finds its place as part of the DevOps practices and hence developers and SRE should work together for the best efforts," Neelanjan Manna said at Conf42 Chaos Engineering 2024. Developers start early and small, and SREs scale it into pipelines, staging and then production.

## What is a resilience probe?

Sayan's definition: a pluggable check you configure once and reuse across experiments. "It's basically a write once, use anywhere kind of a paradigm," he said. You create it globally, attach it to faults, and read the results.

The probe types for Kubernetes infrastructure are HTTP, command, Kubernetes, Prometheus, Datadog, Dynatrace and SLO; Linux infrastructure gets HTTP, command, Datadog and Dynatrace. Uses range from hitting health or downstream URIs and running your own health-check functions, to CRUD on Kubernetes custom resources, PromQL assertions, and checking an SLO's error budget.

What makes them useful is the run mode:

- **SOT**, start of test: assert before chaos begins.
- **EOT**, end of test: assert after it ends.
- **OnChaos**: assert while the fault is active.
- **Continuous**: poll throughout the run.
- **Edge**: assert before and after.

## The demo: delete the cart service

The setup is a GKE cluster with Prometheus and Grafana, running the Online Boutique microservices demo. The target is the cart service, and the fault is a plain pod delete picked from the chaos hub. Three probes go on it:

- An **HTTP probe** in SOT mode, checking that the front end's URL returns a 200.
- A **command probe** in Edge mode, running kubectl get pod in the boutique namespace and asserting that more than zero cart service pods are running.
- A **Prometheus probe** in Continuous mode, asserting that probe success percentage stays at or above 90.

The cart QPS drops in Grafana as the pod dies. The HTTP probe passes with a 200. The command probe passes: the expected value was greater than zero and the actual value was one. The Prometheus probe fails at 88.33% against the 90 target. The experiment's resilience score comes out at 75, which Sayan sums up as okay, but worth looking into.

That failure is the useful bit. Without the probe, the pod came back in seconds and the shop looked fine, so a human watching the UI would have called it resilient. The probe caught the dip.

## Who should watch

Teams already running LitmusChaos or Harness Chaos Engineering who still check experiment results by eye, and anyone designing pass/fail criteria for chaos in CI/CD. Expect a vendor demo, but the probe modes and the SLO-style thresholds carry over to whatever tooling you use.

## Related Conf42 talks

- Saranya Jena and Sarthak Jain on [resilience in CD pipelines](https://www.conf42.com/Chaos_Engineering_2024_Saranya_Jena_Sarthak_Jain_embracing_resilience_power_cd_pipelines), from the same event.
- Uma Mukkara on [continuous resilience](https://www.conf42.com/Chaos_Engineering_2023_Uma_Mukkara_continuous_resilience) at Conf42 Chaos Engineering 2023.
- Sayan Mondal on [the cultural mindset behind a chaos platform](https://www.conf42.com/Chaos_Engineering_2025_Sayan_Mondal_cultural_mindset_platform) at Conf42 Chaos Engineering 2025.

[Watch the talk on YouTube](https://youtu.be/_nvpNdvqfvk).

## Watch the talk

[Chaos Validation Made Easy: Plug & Play with Resilience Probes](https://www.conf42.com/Chaos_Engineering_2024_Neelanjan_Manna_Sayan_Mondal_chaos_validation_resilience_probes) at Conf42 Chaos Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

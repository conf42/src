# Put chaos experiments inside your internal developer platform

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/chaos2025/chaos-first-platform-engineering-litmus-backstage

In short: Sayan Mondal of Harness at Conf42 Chaos Engineering 2025 shows a chaos-first mindset for IDPs, with a LitmusChaos plugin demo running in Backstage.

If your internal developer platform is the place developers go for everything, it should also be the place they go to break things on purpose. At Conf42 Chaos Engineering 2025, [Sayan Mondal](https://www.conf42.com/Chaos_Engineering_2025_Sayan_Mondal_cultural_mindset_platform), Senior Software Engineer at Harness and a maintainer and community manager of LitmusChaos, made the case for a chaos-first mindset in platform engineering, then demoed the Litmus plugin for Backstage.

## IDPs are great until something breaks

Mondal's framing: internal developer platforms are self-service portals for infrastructure, deployments and governance, and they work beautifully on a sunny day. Cloud native systems, though, are hundreds of small services across clusters, talking over networks to APIs and data stores. His example is an authentication service going down and taking payments, dashboards and notifications with it, the classic cascading failure.

So the chaos-first principle: treat failure as inevitable, inject it early and often, and make resilience part of the platform instead of a fire drill after an outage. He's clear that this is one more layer on top of what platform teams already think about.

## Four pillars for chaos in a platform

The plan he lays out is a sensible order of operations:

1. **Define and execute experiments** that fit your stack, whether cloud native, legacy, Linux, Windows or mainframe. Manual at first, to learn where things break.
2. **Chaos as a service**, so application teams can switch experiments on and off themselves without a ticket.
3. **Chaos in CI/CD**, so every release gets tested against failure before production.
4. **Observability and automated evaluation**, so the impact of each experiment is measured rather than eyeballed.

## The demo: Litmus inside Backstage

The demo is the part platform engineers will want to copy. Setup is two config edits. In Backstage's `app-config.yaml` you point at your Litmus URL and supply a Litmus auth token, created in the ChaosCenter account settings under API tokens (with a TTL of your choice) and exported as an environment variable. In the entity YAML you add an annotation with your Litmus project ID.

Once installed, a component page in Backstage gets a Litmus tab: experiment and API docs, the ChaosHub with its catalogue of faults (node power-off, Docker faults, pod memory hog, pod delete and so on), the chaos infrastructure and the experiment runs. Mondal shows the execution plane running in a `backstage` namespace with cluster-wide access, targets the Podtato Head demo app in a `demo` namespace, and re-runs a pod-delete experiment with an HTTP health probe, watching the new run appear in Backstage. Add Prometheus and Grafana and you'd see the impact there too.

The punchline is less about the plugin than the pattern: the developer portal becomes the single place where services, their owners and their resilience tests live together. Fewer tabs, fewer excuses.

## Where he wants the field to go

He ends with three asks for the chaos engineering community: a maturity model so organisations can see where they stand, chaos budgets and guardrails that define acceptable disruption per component, and better automated evaluation wired into existing monitoring.

## Who should watch

Platform teams running Backstage who want resilience testing in the golden path, and Litmus users who haven't tried the plugin yet. It's an intro-plus-demo talk; the first half covers ground that chaos engineers know well, so experienced practitioners can jump to the demo. It's also a talk by a Litmus maintainer showing Litmus, which is exactly why the setup steps are precise.

## Related Conf42 talks

- [Chaos Validation Made Easy: Plug & Play with Resilience Probes](https://www.conf42.com/Chaos_Engineering_2024_Neelanjan_Manna_Sayan_Mondal_chaos_validation_resilience_probes) by Neelanjan Manna and Sayan Mondal at Conf42 Chaos Engineering 2024, the probe side of the same toolkit.
- [Embracing Resilience: Unleashing the Power of Chaos Engineering in CD Pipelines](https://www.conf42.com/Chaos_Engineering_2024_Saranya_Jena_Sarthak_Jain_embracing_resilience_power_cd_pipelines) by Saranya Jena and Sarthak Jain at Conf42 Chaos Engineering 2024, for pillar three.
- [3 Practices to Ensure a Smooth Platform Engineering Adoption](https://www.conf42.com/DevOps_2024_Caio_Medeiros_Pinto_smooth_platform_engineering_adoption) by Caio Medeiros Pinto at Conf42 DevOps 2024.

[Watch Sayan Mondal's talk](https://www.conf42.com/Chaos_Engineering_2025_Sayan_Mondal_cultural_mindset_platform) or the [YouTube recording](https://youtu.be/6dOWiZqjy2g).

## Watch the talk

[Cultural Shifts: Fostering a Chaos First Mindset in Platform Engineering](https://www.conf42.com/Chaos_Engineering_2025_Sayan_Mondal_cultural_mindset_platform) at Conf42 Chaos Engineering 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

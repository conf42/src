# Cloud-native uptime in one checklist, from failover to SLOs

Conf42 Blog, 2026-11-30. https://www.conf42.com/blog/sre2025/cloud-native-reliability-checklist-failover-self-healing

In short: Adobe's Viralkumar Ahire at Conf42 SRE 2025 gives a lightning tour of multi-region failover, self-healing automation and AI-assisted reliability.

Redundancy you haven't tested is a rumour. That's the sharpest line of thinking in Viralkumar Ahire's talk at Conf42 Site Reliability Engineering 2025, where the Senior Cloud Platform Developer at Adobe, with over 20 years in the industry, compressed cloud-native reliability into a few minutes: multi-region failover you actually drill, self-healing automation so a human isn't paged for the routine, AI to cut alert noise, and SLOs to keep everyone honest.

This is a lightning talk, a handful of minutes long. Think of it as a checklist you can hand to a team starting out, not a case study.

## Reliability is an architecture goal

Ahire's starting point is that downtime is a business risk before it's a technical one: revenue, customer satisfaction and brand trust all take the hit. In always-on systems, reliability has to be intentional. Reacting to incidents isn't enough; you need to prevent them, detect them early and recover fast, which starts with treating reliability as a core architectural goal rather than an operations afterthought.

He names the familiar cloud-native pains: latency spikes from autoscaling, cascading failures between services, and fatigue from noisy alerts, all amplified by ephemeral infrastructure. The fix he points to is visibility: knowing what is happening, when and why.

## Multi-region only counts if you drill it

Geographic redundancy protects against zone outages, network disruption and provider failures. Ahire's caveat is the useful part: redundancy isn't enough, you have to test it, with regular failover drills, chaos engineering and synthetic traffic before a real incident does the testing for you. Active-active gives the best availability but costs more engineering effort, a trade-off worth making explicit.

## Humans don't scale, runbooks can

On self-healing he lists the toolbox: Kubernetes restarting containers, Terraform rebuilding infrastructure declaratively, Ansible automating incident responses. The goal is detect, react and recover, ideally without paging anyone at 3am.

He's measured about AI. Models can forecast anomalies, filter alerts to reduce fatigue and speed up root cause analysis, and he names New Relic AI, Dynatrace and Azure Monitor as platforms already embedding it. His framing is that this is about giving engineers superpowers, not replacing them.

## The checklist

His closing list is worth pinning:

- Design for failure and simulate it with chaos tools.
- Automate deployments.
- Observe everything: logs, metrics, traces and real user data.
- Make reliability a shared responsibility, not just the SRE team's job.
- Define SLIs, SLOs and error budgets.
- Adopt infrastructure as code and GitOps workflows.

The takeaway he leaves with is that resilience is ultimately about earning users' trust, and that cloud-native reliability is a continuous journey of better design, smarter automation and a collaborative culture.

## Who should watch

Teams early in their cloud-native reliability journey and managers who need a five-minute primer before a planning session. Experienced SREs won't find new material here, but it's a tidy summary to share.

## Related Conf42 talks

- Ana Van Straaten on [preparing for disaster by going multi-region](https://www.conf42.com/Cloud_Native_2022_Ana_Van_Straaten_going_multi_region).
- Ryan Guest on [a cloud architecture for embracing failover at Salesforce](https://www.conf42.com/Chaos_Engineering_2021_Ryan_Guest_cloud_architecture_embracing_failover).
- Leonid Belkind on [chaos engineering, generic mitigations and self-healing systems](https://www.conf42.com/Chaos_Engineering_2021_Leonid_Belkind_generic_mitigations_self_healing_systems).

[Watch Viralkumar Ahire's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Viralkumar_Ahire_cloud_native_reliability)

[Watch the talk on YouTube](https://youtu.be/wzNfR0eR660).

## Watch the talk

[Cloud-Native Reliability Strategies: Best Practices for Ensuring Uptime and Performance in Cloud-Based Environments](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Viralkumar_Ahire_cloud_native_reliability) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

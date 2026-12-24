# Multi-cloud needs one SRE playbook, not one per cloud

Conf42 Blog, 2026-12-02. https://www.conf42.com/blog/sre2025/multi-cloud-sre-reduce-operational-overhead

In short: Arun Pandiyan Perumal of Adobe at Conf42 SRE 2025 on SLOs, unified observability, IaC and shared IAM to tame multi-cloud operational overhead.

Every extra cloud provider brings its own APIs, its own monitoring console and its own IAM model, and the operational cost compounds. At Conf42 SRE 2025, Arun Pandiyan Perumal, Site Reliability Engineer at Adobe, argued that the fix is standardisation: one set of SLOs, one observability pipeline and one automation approach that spans every cloud you run.

It is a broad, survey-style talk that covers a lot of ground quickly. Treat it as a checklist for a multi-cloud reliability programme rather than a war story.

## Four ways multi-cloud hurts

Arun starts by naming the complexity precisely, which is more useful than it sounds:

- **Architectural complexity.** Different architectures, APIs and service offerings per provider.
- **Visibility gaps.** Each cloud ships different monitoring tools and standards.
- **Data silos.** Separate logging and monitoring per cloud fragments the data, so nobody gets a whole-system view.
- **Scalability and cost.** Data ingestion and retention across clouds grow faster than budgets.

If you have ever correlated an incident across two vendor consoles in two browser tabs with two clocks, you know which one stings most.

## SRE as the common language

The core argument is that SLIs, SLOs and error budgets give you a provider-neutral way to talk about reliability. SRE brings consistent processes, tools and practices across clouds, and cross-functional collaboration between ops, development, security and the providers themselves. Tie those objectives to business priorities, he says, and reliability work stops being a side quest.

On architecture he recommends microservices or modular designs that scale and update independently, active-active or active-passive strategies across clouds for failover, and regular tests of the fallback paths. Data consistency and replication across clouds get specific attention, with a warning about excessive replication overhead.

## Automate it once, run it everywhere

The overhead reduction comes from a few habits:

- **Infrastructure as code** to cut manual changes and configuration drift.
- **Standardised CI/CD pipelines** across providers, so a deploy looks the same wherever it lands.
- **Configuration management and policy enforcement** with Ansible, Chef, Puppet and Open Policy Agent.
- **Self-healing mechanisms** that detect and recover from failures without a human.
- **Platform engineering** with self-service portals, so developers can ship without infrastructure expertise.

For observability, he points to OpenTelemetry, Prometheus and Grafana to aggregate metrics, logs and traces from every vendor into a single view, plus distributed tracing across services and unified incident workflows to keep alert noise down. Chaos-style fault injection across clouds is how you prove the failover strategy works before an outage proves it doesn't.

## Security that doesn't fork per provider

The security section mirrors the rest: unified scanning and continuous posture management for a consistent baseline, a centralised IAM with least-privilege access across clouds, encryption at rest and in transit with key management that works across providers, and zero trust for every communication between services and users.

He closes with trends: more serverless and function-as-a-service, AIOps for managing scale, continuous resilience testing, and stricter data governance regulation.

## Who should watch

Teams that have just gone from one cloud to two, and leads writing the case for a platform team. Seasoned multi-cloud operators will recognise most of the list; the value is in seeing it laid out as one connected programme rather than a pile of tools.

## Related Conf42 talks

- [Leonardo Murillo on GitOps for multi-cloud with Crossplane and Flux2](https://www.conf42.com/Cloud_Native_2021_Leonardo_Murillo_gitops_multicloud_crossplane_flux2), the IaC piece made concrete.
- [Rafal Leszko's 5 Levels of High Availability: from Multi-instance to Hybrid Cloud](https://www.conf42.com/Site_Reliability_Engineering_2021_Rafal_Leszko_high_availability_multiinstance_hybrid_cloud).
- [Adrienne Tacke on multi-cloud clusters in real-world scenarios](https://www.conf42.com/Cloud_Native_2021_Adrienne_Tacke_multicloud_magic_clusters), for the data side of spanning providers.

[Watch Arun Pandiyan Perumal's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Arun_Pandiyan_Perumal_managing_multi_cloud) from [Conf42 SRE 2025](https://www.conf42.com/sre2025).

[Watch the talk on YouTube](https://youtu.be/EZsB8OvgUNs).

## Watch the talk

[Managing Multi-Cloud Complexity: How Effective SRE Can Reduce Operational Overhead and Improve Performance](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Arun_Pandiyan_Perumal_managing_multi_cloud) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

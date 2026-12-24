# Multi-tenant SaaS: share the building, never the apartment

Conf42 Blog, 2026-12-05. https://www.conf42.com/blog/cloud2025/multi-tenant-saas-isolation-without-silos

In short: Expedia Group's Shinu Pushpan at Conf42 Cloud Native 2025 on multi-tenant SaaS design, from data isolation patterns to security layers and noisy neighbours.

Multi-tenancy is an apartment building: everyone shares the walls and the plumbing, and nobody should be able to walk into the neighbour's kitchen. At Conf42 Cloud Native 2025, Shinu Pushpan, Principal Software Development Engineer at Expedia Group, used that analogy to frame a structured overview of multi-tenant SaaS: how to separate tenant data, how to secure the boundaries, and how to stop one busy customer slowing down everyone else.

It's an architecture primer, organised as a tour of decisions rather than a war story. Good for anyone about to build, or inherit, a SaaS backend.

## The trade you're making

Shinu sets multi-tenant against single-tenant on four axes. Isolation: single-tenant gets dedicated infrastructure, multi-tenant gets virtual isolation through data partitioning. Cost: shared infrastructure is cheaper. Customisation: single-tenant can do anything per customer, multi-tenant is limited because everyone runs the same software. Maintenance: one codebase means one update for everyone, instead of patching every instance separately.

That last point is the quiet win. Anyone who has run a fleet of per-customer deployments knows the pain of a security fix that has to be rolled out N times, each with its own quirks.

## Three ways to store tenant data

The core of the talk is the data layer, with three patterns:

- **Shared database, shared tables**: every row carries a tenant ID. The most cost-effective, and the one where a missing `WHERE tenant_id = ?` becomes an incident.
- **Shared database, separate tables or schemas**: one database, one schema per tenant.
- **Separate databases**: full isolation and maximum customisation, at higher infrastructure and maintenance cost.

He doesn't declare a winner, which is right; the choice depends on how much isolation your customers and regulators demand and what you can afford to operate.

## Security at every layer

On security Shinu describes a zero-trust model that verifies every request at each layer, JSON Web Tokens for stateless authentication, and authorisation that combines role-based and attribute-based rules so permissions can depend on context. Data privacy controls add classification and geographic controls for regional compliance. Cross-tenant measures include network segmentation, real-time threat detection and resource limits.

## Noisy neighbours and other residents

Performance gets its own section: autoscaling on real-time demand, caching with a separate cache per tenant, load balancing that considers capacity, response time and tenant priority, and handling peak periods with automated scaling and request prioritisation.

The challenges slide is the most honest part. Preventing data leaks across tenant boundaries, implementing row-level security and respecting data residency rules. The noisy-neighbour problem, where one high-usage tenant degrades everyone else, which needs fair scheduling and tenant-specific SLAs. And customisation, where supporting per-tenant configuration without forking the codebase means managing schema variations, custom workflows and feature toggles carefully.

He closes with trends he sees coming: ML-driven resource prediction, serverless multi-tenancy, edge deployment for lower latency, and security frameworks that pair zero trust with AI threat detection and prepare for post-quantum encryption. Treat the figures on that slide as forward-looking industry claims rather than results from his own systems.

## Who should watch

Engineers designing a new SaaS product, and teams deciding whether their shared-table schema can survive the next enterprise customer's security questionnaire. Seasoned SaaS architects will know most of the material; it's a well-organised map rather than a new route.

## Related Conf42 talks

- [Lahiru De Silva on Kubernetes multi-tenancy isolation](https://www.conf42.com/DevSecOps_2026_Lahiru_De_Silva_kubernetes_multitenancy_isolation), the same boundaries enforced at the cluster level.
- [Piotr Zaniewski on multi-tenant GPU sandboxes](https://www.conf42.com/Kube_Native_2025_Piotr_Zaniewski_sandboxes_gpu_multitenant), noisy neighbours when the shared resource is a GPU.
- [Sam Williams on building a serverless-first SaaS startup in 30 days](https://www.conf42.com/Cloud_Native_2023_Sam_Williams_serverless_first_saas_startup_in_30_days), the startup end of the spectrum.

[Watch Shinu Pushpan's talk](https://www.conf42.com/Cloud_Native_2025_Shinu_Pushpan_saas_multitenancy_security)

[Watch the talk on YouTube](https://youtu.be/SUDcQ4TiEnY).

## Watch the talk

[Optimizing Multi-Tenant SaaS: Scalable Architectures for Performance, Security, and Cost Efficiency](https://www.conf42.com/Cloud_Native_2025_Shinu_Pushpan_saas_multitenancy_security) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

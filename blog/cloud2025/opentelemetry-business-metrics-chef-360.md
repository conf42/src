# OpenTelemetry can bill your SaaS customers, not just debug it

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/cloud2025/opentelemetry-business-metrics-chef-360

In short: Brian Loomis of Progress at Conf42 Cloud Native 2025 on tiered OpenTelemetry collectors that drive consumption billing and cluster bursting in Chef 360.

Logs tell a developer why a request failed; they do not tell the business what a customer used. Brian Loomis, Director of Architecture at Progress, showed at Conf42 Cloud Native 2025 how his team added OpenTelemetry to Chef 360, a multi-tenant SaaS on consumption billing, so the same telemetry that watches the clusters also meters usage, warns customers before they hit their licence limit and triggers new clusters when one fills up.

It is a vendor-architecture talk about Progress Chef's own system, built around a prototype and a sample implementation, and it is refreshingly specific.

## Your billing unit is not your cloud bill

The mismatch Brian describes is the heart of it. Progress pays its cloud provider for CPU minutes, disk and EKS containers. Customers buy something else: DevOps minutes, jobs, job nodes. Classic logs and events track API calls and infrastructure, which correlate with the implementation, not with what the customer is paying for.

That gap hurts both sides. Customers who cannot see their usage either overbuy and end up with something that looks like shelfware, or they cap themselves to avoid another round with procurement. Either way the conversation the vendor actually wants, pay for what you use, never happens.

Meanwhile, debug logging everywhere does not scale. With a hundred tenants in one cluster and ephemeral containers that live for minutes, finding one customer's operation is the proverbial needle in a haystack, and your developers quietly become tier three support. Brian has a name for trawling interleaved logs across services: "data dog diving".

## Two tiers of collectors, two feedback loops

The architecture uses tiered OpenTelemetry collectors. Each customer deployment runs local collectors that feed a local telemetry dashboard. From there, data is optionally anonymised and forwarded over OTLP to a global collector operated by Chef and Progress. The customer controls the local tier, so they decide whether the vendor sees none, some or all of it, and can dial it up during troubleshooting and back down afterwards. Tenant data stays separated, which logs alone make hard.

Two feedback loops are what make it more than dashboards. The local collector signals the tenant provisioner when a cluster nears capacity, and the provisioner spins up a new cluster and routes new workloads there. The global collector signals billing when a customer approaches their contractual limit, so they can be offered an upgrade before work stalls. A short animation in the talk shows a red and a blue customer filling one cluster, bursting into a second, and blue buying more jobs rather than waiting.

Collectors also aggregate: five or ten API calls become one billable business operation.

## Same chart everywhere

A design rule worth copying: the Helm chart and telemetry pattern are identical whether Chef 360 runs as hosted SaaS, in a customer's cloud, on-prem or air-gapped. Decoupling the business unit (a job node) from the physical cluster is also how they get past what Brian calls the horizontal pod autoscaling ceiling: if a customer needs 500 scale units and a cluster tops out at 100, the provisioner simply knows to place four more.

The production service is Go on AWS EKS in scratch containers; the public sample is in .NET. He is clear about what is not done yet: moving workloads between cloud and on-prem, pinning tenants to clusters for GDPR regions, and smarter ML-driven provisioning.

## Who should watch

Anyone running multi-tenant SaaS with usage-based pricing, and platform teams arguing about whether OpenTelemetry is worth the effort beyond tracing. Brian found it pretty approachable, which is a useful data point against its reputation.

## Related Conf42 talks

- [Bruno Ferreira on optimising observability with the OpenTelemetry Collector](https://www.conf42.com/DevOps_2024_Bruno_Ferreira_observability_opentelemetry_collector) goes deeper on collector pipelines.
- [Prathamesh Sonpatki's handbook to OpenTelemetry metrics](https://www.conf42.com/DevOps_2024_Prathamesh_Sonpatki_handbook_opentelemetry_metrics) is the metrics primer this design leans on.
- [Narendra Reddy Sanikommu on OpenTelemetry's messy problems](https://www.conf42.com/Observability_2025_Narendra_Reddy_Sanikommu_opentelemetry_messy_problems) is the honest counterweight.

[Watch Brian's talk](https://www.conf42.com/Cloud_Native_2025_Brian_Loomis_observability_insights_telemetry)

[Watch the talk on YouTube](https://youtu.be/ToNCxx8Ljgk).

## Watch the talk

[Unlocking Business Insights with OpenTelemetry: Beyond Logging for Cloud-Native Applications like Chef360™](https://www.conf42.com/Cloud_Native_2025_Brian_Loomis_observability_insights_telemetry) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

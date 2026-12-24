# Multi-tenancy, explained by a product manager who has to pay for it

Conf42 Blog, 2026-12-05. https://www.conf42.com/blog/cloud2025/multi-tenancy-saas-product-management-kwalee

In short: Waqas Khan of Kwalee at Conf42 Cloud Native 2025 on moving SaaS to multi-tenant, with shared instances, isolated data and feature flags.

Onboarding customer number 20,000 should not mean provisioning server number 20,000. At Conf42 Cloud Native 2025, Waqas Khan, a lead technical product manager at Kwalee and a software engineer by training, made the product-side case for multi-tenant architecture: one shared code base and infrastructure, data isolated per tenant, and the cost and maintenance savings that follow.

It is a product management talk more than an engineering one, and Waqas says so: he deliberately skips database security internals. What you get is the business logic of multi-tenancy, a few case studies and a practical list of things that go wrong.

## One instance, many isolated tenants

The definition is simple. In single tenancy, each customer gets its own instances and its own database. In multi-tenancy, customers share instances and infrastructure while their data stays isolated. His worked example: an ERP product serving 20,000 customers with identical features but their own branding. Instead of a separate set of EC2 instances per customer, you keep one code base, scale it horizontally as load grows, and give each new customer its own isolated data space, which he notes AWS database services can provide.

The payoff he lists: lower costs, easier maintenance and updates, and faster scaling. A bug gets fixed once and rolls out to everyone.

## The case studies

Waqas cites Grandstream's migration from single to multi-tenant setup, where new tenant setup time went from 232 hours to 106, client migration took under 76 hours, and bug fix times dropped from five hours to between one and two and a half. He also points to Salesforce, Shopify and Uber as well-known examples of the model, noting Salesforce has not published figures. These are his reports of public material rather than Kwalee internals.

## What can bite

He is direct about the risks. Data isolation and security are the big one; he argues modern encryption and data security tooling have reduced that risk to the point where large players are comfortable with it, but it remains the thing no customer will compromise on. Performance management and noisy-neighbour resource allocation come next, then scaling. And balancing per-tenant customisation against simplicity is a constant tension, because there is only one instance to keep healthy. Without solid backups and a fallback plan, that one instance is a single point of failure.

## Feature flags become infrastructure

His best-practice list (security first, performance tuning, backups, role-based access) ends with the point most worth stealing: once hundreds of thousands of customers share one deployment, feature flags are how you give some tenants a feature and not others. They need to be properly implemented, managed and optimised in the code base, whether built in-house or bought from a third party, which he frames as a product decision.

## Who should watch

Product managers and engineering leads deciding whether, or when, to go multi-tenant, and founders who want the cost argument laid out. Engineers looking for tenant isolation patterns at the database or Kubernetes level should pair it with something more technical.

## Related Conf42 talks

- [Lahiru De Silva (WSO2) on cell-based isolation for multi-tenant platforms on Kubernetes](https://www.conf42.com/DevSecOps_2026_Lahiru_De_Silva_kubernetes_multitenancy_isolation) at Conf42 DevSecOps 2026.
- [Ryan Vila (Harness) on feature flags as a cloud-native migration safety net](https://www.conf42.com/Cloud_Native_2026_Ryan_Vila_feature_flags_migration) at Conf42 Cloud Native 2026.

[Watch Waqas Khan's talk](https://www.conf42.com/Cloud_Native_2025_Waqas_Khan_multitenancy_optimization_strategy), part of [Conf42 Cloud Native 2025](https://www.conf42.com/cloud2025).

[Watch the talk on YouTube](https://youtu.be/124pAAE1Q1Q).

## Watch the talk

[Optimizing Product Management with Multi-Tenancy Architecture: Strategies and Insights](https://www.conf42.com/Cloud_Native_2025_Waqas_Khan_multitenancy_optimization_strategy) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

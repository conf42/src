# Build composite SLOs from user journeys, then pick the tool

Conf42 Blog, 2026-12-01. https://www.conf42.com/blog/sre2025/composite-slos-from-user-journeys

In short: Siddharth Joshi of Nagarro at Conf42 SRE 2025 on SLO management - critical user journeys, composite SLOs and how Harness and Nobl9 compare.

A checkout page and an order-confirmation email don't deserve the same SLO. At [Conf42 SRE 2025](https://www.conf42.com/sre2025), Siddharth Joshi, a senior staff engineer and DevOps tech lead at Nagarro with 12 years in IT, argues that SLOs for complex systems should be designed from critical user journeys, combined into composite SLOs, and managed as a lifecycle, with dedicated SLO management products doing the heavy lifting.

The first third is a solid SRE refresher. The value is in the e-commerce worked example and the closing product comparison.

## The 100 percent myth, again

Joshi starts where SRE always starts: developers want to ship fast, operations want stability, and SRE (introduced at Google in the early 2000s) gives both a shared set of numbers. SLIs measure service quality (availability, throughput, latency), SLOs set internal targets, SLAs are the contract with consequences. Then the misconception he wants to kill: aiming for 100 percent reliability. Systems go down in practice, and chasing perfection means developers can't work on features or innovation. The error budget is the agreed amount of unavailability the team can tolerate: budget left means ship features, budget threatened means work on reliability.

The practices that make it real are monitoring with the right metrics and alerts on the error budget, demand forecasting and capacity planning, change management and emergency response, and managing operational toil.

## Why SLOs go wrong in microservices

The challenges list is the honest part. SLOs often don't line up with business goals, because teams measure what is easy instead of what the business cares about. Targets get set without historical data, so they end up unrealistic. In distributed systems with interdependent microservices and APIs, it is hard to pinpoint which service broke the SLO. Teams forget to prioritise components by what users actually do. Tooling has limits. And systems change constantly with continuous deployment, so SLOs must be revisited as features land.

His approach: understand the system, map critical user journeys, design SLOs for the critical services, set metrics, and use them effectively.

## Pre-purchase matters more than the email

The worked example is an online shop. Joshi splits the journey into pre-purchase (browse the store, add to cart, pay) and post-purchase (warehouse receives and dispatches, invoicing, email confirmation). In pre-purchase, availability matters more than latency, and website availability ranks slightly above payment availability, because if the site is down nobody gets as far as paying. In post-purchase, warehouse and invoicing outrank email: a confirmation that arrives late is fine, an order that never dispatches is not.

From there the method is mechanical in a good way. Identify the services (store website, payment, invoicing, emailing, warehousing), set individual SLOs per service for availability and latency, combine them into composite SLOs for the pre- and post-purchase experiences, and aggregate those into an overall picture of system reliability. A composite SLO answers the question your VP actually asks: is the shop working?

## Where the products fit

Joshi then surveys the market. He puts Harness and Nobl9 out front for SLO management specifically: both support composite SLOs and user journeys, Harness offers service reliability management and governance via Open Policy Agent, and Nobl9 keeps several years of historical data to inform decisions. He groups FireHydrant, Squadcast, ServiceNow and New Relic under monitoring and incident management rather than dedicated SLO tooling. His comparison grid covers real-time error budget tracking, mapping SLOs to business capabilities, RCA, custom dashboards and reports, automation and auditing. As with any vendor grid in a talk, it is one practitioner's view; run your own trial against your own journeys.

## Who should watch

SREs and platform leads whose SLOs exist on paper but don't drive decisions, and anyone evaluating SLO platforms. If you already run composite SLOs in Nobl9 or similar, the refresher will be familiar; the journey breakdown might still be worth stealing for your next workshop.

## Related Conf42 talks

- [Techniques for SLOs and Error Budgets at Scale](https://www.conf42.com/Observability_2023_Fred_Moyer_slos_error_budgets_scale), Fred Moyer, Conf42 Observability 2023
- [Avoiding Goodhart's Law - Use SLO's as Tools Not Cudgels](https://www.conf42.com/Site_Reliability_Engineering_2021_Marco_Coulter_aviuding_Goodharts_Law_SLOs_Tools_Cudgels), Marco Coulter (Tech-Whisperer.com), Conf42 SRE 2021
- [Alerting on SLOs and Error Budget Policies](https://www.conf42.com/Site_Reliability_Engineering_2022_Ricardo_Castro_alerting_slos_error_budget_policies), Ricardo Castro (Anova), Conf42 SRE 2022

[Watch Siddharth Joshi's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Siddharth_Joshi_reliability_excellence_slo)

[Watch the talk on YouTube](https://youtu.be/0ctN3zcZN5w).

## Watch the talk

[Reliability Excellence with SLO Management Products](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Siddharth_Joshi_reliability_excellence_slo) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

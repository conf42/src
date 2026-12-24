# Observability pays off when app metrics line up with business ones

Conf42 Blog, 2026-11-30. https://www.conf42.com/blog/sre2025/observability-contexts-correlate-business-metrics

In short: Kloudfuse's Swapnil Kulkarni at Conf42 SRE 2025 on the six contexts of observability and why correlating app and business metrics matters most.

Nobody is debating whether to have observability anymore. At Conf42 Site Reliability Engineering 2025, Swapnil Kulkarni, founding member and customer success and solutions architect at Kloudfuse, argued that the real question is whether your telemetry answers the questions each team in the company is actually asking, and that the answer depends on correlating application metrics with business ones.

It's a compact, vendor-neutral talk. Kloudfuse is an observability company, but no product appears on screen; the content is a framework for thinking about who uses the data.

## Six audiences for the same telemetry

Kulkarni walks through the contexts one by one:

- **Technical:** metrics, logs and traces, the raw material. After a deploy, you look at request duration, logs and the processes that are failing.
- **Operational:** SLOs, SLIs, error budgets and incident response, where the question is how errors translate into degradation.
- **Development:** the feedback loop from production to developers: how CI behaves, how a feature flag performs at each stage.
- **User experience:** real user monitoring and synthetic checks. Are customers abandoning carts because of frontend timeouts? Does the site load in five seconds instead of two?
- **Business:** linking a 5xx spike in the checkout service to lost revenue.
- **Security and compliance:** spotting a burst of login attempts from one IP, plus audit trails, access logs and retention rules for GDPR, HIPAA and SOC 2.

The point isn't that every company needs all six. It's that each group consumes the same signals differently, and a dashboard built for one is noise to the others.

## Correlation is the whole game

The core of the talk is the gap between application metrics (latency, error rate, CPU, query time) and business metrics (daily active users, feature adoption, revenue per transaction, conversion, churn). On their own, the first set tells engineers the system is unwell; the second tells leadership that something is costing money. Joined up, they tell you which error is losing which revenue.

His worked example is a payment service across regions throwing 5xx errors that hurt the overall SLO. If the success metrics for purchases and signups carry labels such as user type, region, plan and feature flag, you can slice by those and see that one region on one device type is the problem, then act on it.

## Alert on what the business would page you for

That correlation changes alerting. Instead of a bare alert that the error rate hit 50% over the last five minutes, Kulkarni argues for composite alerts that combine an error spike with a drop in conversions, checkouts or signups. The SLO, in his framing, should mix system health and user experience. The prerequisite is a unified view: when you look at a burst of 500s, you want the time series, the logs and the triggering events side by side rather than in three tools.

## Who should watch

SREs and platform teams trying to get business stakeholders to care about telemetry, and anyone writing SLOs who suspects theirs measure the servers instead of the customers. It's an overview, so it pairs well with a hands-on talk on implementing business metrics.

## Related Conf42 talks

- Madhumita Mantri and Suvodeep Pyne on [troubleshooting real-time business metrics with StarTree ThirdEye](https://www.conf42.com/Internet_of_Things_IoT_2023_Madhumita_Mantri_Suvodeep_Pyne_business_metrics_startree_thirdeye).
- Aswin Kumar on [setting up intelligent observability with a business architecture approach](https://www.conf42.com/Observability_2023_Aswin_Kumar_intelligent_business_architecture_approach).
- Dave McAllister with [Rules of Observability: The Data Edition](https://www.conf42.com/Cloud_Native_2022_Dave_McAllister_observability_data_edition).

[Watch Swapnil Kulkarni's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Swapnil_Kulkarni_observe_or_not)

[Watch the talk on YouTube](https://youtu.be/07azTRE4Pos).

## Watch the talk

[To observe or Not, is not the question](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Swapnil_Kulkarni_observe_or_not) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

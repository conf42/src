# Are you working for the machines, or are they working for you?

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/cloud2024/observability-maturity-reactive-to-autonomous

In short: Indika Wimalasuriya (Virtusa) at Conf42 Cloud Native 2024 on a four-level AWS observability maturity model, from reactive to autonomous

If a page at 3am means you open the laptop and start digging, you are working for the machine. Indika Wimalasuriya, Senior Systems Engineering Manager at Virtusa, opened his Conf42 Cloud Native 2024 talk with that question and answered it with a four-level observability maturity model for AWS: reactive, proactive, predictive, autonomous. His most useful line is the one that limits it: not every system needs to reach the top.

## Why a maturity model at all?

Cloud native removed a lot of overhead and added its own complexity: microservices with long upstream and downstream chains, autoscaling that makes everything dynamic, CI/CD that raised production velocity. Traditional monitoring falls apart here, in his view, and observability without a direction drifts.

A model gives you a north star: where you are, where you're heading, and how you compare with the rest of the industry. He is explicit that his version is a template to customise, not a standard. And every step should be measured against business outcomes, or "your business partners will not see the expected benefits," as Indika Wimalasuriya said at Conf42 Cloud Native 2024.

## What are the four levels?

- **Reactive** (keeping the lights on): some logs, limited metrics, no traces. You find out the app is down from process and infrastructure alerts, or from customers.
- **Proactive**: logs, metrics and traces are all there. Exceptions in logs raise alerts, thresholds fire, and you often know about an incident before customers report it.
- **Predictive**: anomaly detection and forecasting on the same telemetry, so you spot symptoms that drift outside business-as-usual and fix them before they reach users.
- **Autonomous**: the system reads its own telemetry, judges its internal state and runs self-healing remediation without a human in the loop.

He then crosses the levels with the pillars: logs, metrics, traces, alarms, dashboards, canaries (synthetic tests of key journeys), real user monitoring, infrastructure, network and security, and cost. Traces barely exist at the reactive level and become topology-aware, context-propagating distributed traces at the predictive one. RUM starts at proactive. AI and ML appear from predictive upwards.

## Does every system need to be autonomous?

No. It depends on complexity and how mission-critical the system is. "For most of the systems between proactive and predictive will do the job," he said, balancing operations against cost. Mission-critical systems, where any bad customer experience costs money, are the ones that justify predictive and autonomous. Cost goes up as you climb, he notes, but the higher levels take out human effort, so the bill can come down by the end of the journey.

## What does it look like on AWS?

His reference setup is an app with a front end, microservices and a database, wired up in this order:

1. **Real user monitoring first** (CloudWatch RUM, a snippet in the front-end code), because front-end performance is what users see.
2. **APM with distributed tracing**, via OpenTelemetry, to get a service map and follow a request from the browser through API Gateway to the SQL. This is where he spends the most time: without trace context, a DBA who spots a slow query can't tell which journey or which user triggered it.
3. **Logs into CloudWatch** through the CloudWatch agent, with log anomaly detection on, so a new error class alerts the day it appears, not when someone asks how long it has been going on.
4. **Metrics with CloudWatch anomaly detection**, which learns upper and lower bands instead of fixed thresholds.
5. **Amazon CodeGuru** for application profiling and **Amazon DevOps Guru** for account-wide ML anomaly detection.
6. SLIs, SLOs and error budgets, plus infrastructure monitoring.

KPIs to track the climb: mean time to detect, mean time to resolve, mean time between failures, and SLO achievement.

## Which pitfalls does he call out?

Mind log retention, or the logs are gone when you need them a week later. Keep granular metrics and traces; high-level views hide the ground-level detail. Don't forget systems that don't feel critical but are. Centralise telemetry instead of building tool or data silos. And enable detailed monitoring and anomaly features knowingly, because on AWS they cost money.

His outlook: near term, OpenTelemetry adoption for full-stack tracing; mid term, built-in AI/ML in observability tools; long term, the machines working for you. He closed with a bet that AWS, on the strength of CloudWatch Application Signals and log anomaly detection from re:Invent, would move into the leaders' quadrant of Gartner's observability rankings.

## Who should watch?

Engineering managers and SREs who need a vocabulary for where their observability stands and a sequence for improving it on AWS. It is a framework talk with service names, not a hands-on demo.

## Related Conf42 talks

- Indika Wimalasuriya on [AWS observability anti-patterns](https://www.conf42.com/Observability_2024_Indika_Wimalasuriya_ally_antipatterns_aws) at Conf42 Observability 2024.
- Indika Wimalasuriya on [AIOps for resilience on AWS](https://www.conf42.com/DevSecOps_2024_Indika_Wimalasuriya_aiops_resilience_aws).
- Birol Yildiz on [AIOps and alert noise](https://www.conf42.com/DevSecOps_2024_Birol_Yildiz_aiops_alert_noise).

[Watch Indika Wimalasuriya's talk](https://www.conf42.com/Cloud_Native_2024_Indika_Wimalasuriya_observability_maturity_model)

[Watch the talk on YouTube](https://youtu.be/rmdzhO9paZ4).

## Watch the talk

[Observability Maturity Model for AWS – From Reactive to Autonomous](https://www.conf42.com/Cloud_Native_2024_Indika_Wimalasuriya_observability_maturity_model) at Conf42 Cloud Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

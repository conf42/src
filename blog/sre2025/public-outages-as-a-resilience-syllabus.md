# Famous outages make a good syllabus for failure-resilient systems

Conf42 Blog, 2026-12-01. https://www.conf42.com/blog/sre2025/public-outages-as-a-resilience-syllabus

In short: Botanixlabs DevOps lead Onyebuchi Mark Irozuru at Conf42 SRE 2025 on antifragility, chaos engineering and the failure patterns behind public outages.

Onyebuchi Mark Irozuru, DevOps lead at Botanixlabs, opened his talk at [Conf42 Site Reliability Engineering 2025](https://www.conf42.com/sre2025) with a confession: he loves failures, because "each failure teaches us something profound about our system that success could never teach us." What follows is a tour of resilience engineering built on that idea: five pillars for designing systems that expect to break, and a catalogue of well-known public outages grouped by the failure pattern behind them.

He says up front that he kept it high-level. This is an overview and a reading list, not a hands-on session, and it works best as the latter.

## Uptime is a lagging indicator

The talk starts at 3am with red dashboards, a disconnected microservice and a boss on the line, then zooms out. In a system with thousands of components something is always failing, so the useful questions are when, how, and at what cost. Irozuru's example of cost is the 2017 Amazon S3 outage, which he says cost companies more than $150 million and rippled through every industry that leaned on it.

His argument is that classic reliability engineering, maximum uptime through redundancy and fault tolerance, is necessary but no longer sufficient. Uptime and availability metrics tell you how you did; they don't tell you how the system will behave under a failure you haven't seen.

## Five pillars, one of them borrowed from Taleb

The pillars he proposes are antifragile architecture, chaos engineering, circuit breaker design, dynamic resource allocation, and monitoring and observability.

Antifragility is the most interesting framing: resilient systems resist disruption, while antifragile ones get stronger from it, using chaos input, real-time feedback and diversification. Chaos engineering is the practical route there, and he points to Netflix's Chaos Monkey terminating production instances as the origin story. The reasoning is simple: traffic spikes and failures will happen anyway, so better to cause them yourself while you are watching.

Circuit breakers isolate unhealthy nodes so traffic goes only to healthy ones and failures don't cascade. Dynamic resource allocation covers Kubernetes pod autoscaling, predictive scaling from historical patterns, resource pools that redistribute capacity during degradation, and load management that prioritises traffic by business impact. Monitoring needs baselines, automatic anomaly detection and a hard line between noise and actionable signals, because waking engineers for unactionable alerts is its own reliability problem.

## Outages, sorted by cause

The middle of the talk is the part to bookmark. Irozuru sorts public incidents into three families and names examples for each:

- **Cascading failures and retry storms:** Slack's 2021 global outage, the Netflix Christmas Eve outage in 2012, and the 2020 Robinhood trading outage as resource contention.
- **Operational failures:** configuration drift (a Salesforce database outage in 2019), deployment and migration problems (the TSB Bank migration in 2018, the Knight Capital trading loss in 2012, the 2017 S3 outage), and human error, with the 2017 GitLab incident in which an engineer deleted a production database.
- **Software failures:** resource exhaustion (a GitHub incident in 2018, a Reddit outage in 2016) and dependency failures (a Stripe API outage in 2019, the Fastly CDN outage in 2021).

Reading the public postmortems for that list is a solid weekend of resilience education.

## What five nines actually asks for

He closes on 99.999% availability, which is about five minutes of downtime a year, and what it demands: no single points of failure, zero-downtime deployments with rollback, partial availability during degradation, redundant infrastructure and network paths, comprehensive monitoring, and resilience patterns in the code. The toolkit to get there: architecture reviews and failure modelling to find fragile dependencies, sound foundational code patterns, and SLIs, SLOs and error budgets with real-time dashboards.

## Who should watch

Engineers building their first resilience programme who want a structured vocabulary and a list of famous incidents to study, and team leads who need material for a lunch-and-learn. If you've already read most of those postmortems, skip to the failure-pattern section.

## Related Conf42 talks

- [Chaos engineering war games: prepare for the unexpected](https://www.conf42.com/Chaos_Engineering_2024_Gabor_Gerencser_war_games), Gabor Gerencser (Vodafone UK), Conf42 Chaos Engineering 2024
- [Implementing chaos engineering in a risk-averse culture](https://www.conf42.com/Chaos_Engineering_2024_Kyle_Shelton_risk_averse_culture), Kyle Shelton (Toyota), Conf42 Chaos Engineering 2024
- [Cloud native resilience: building scalable and fault-tolerant systems](https://www.conf42.com/Cloud_Native_2025_Praful_Konduru_resilience_scalability_faulttolerance), Praful Konduru (Meta), Conf42 Cloud Native 2025

[Watch Onyebuchi Mark Irozuru's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Onyebuchi_Mark_Irozuru_engineering_failure_resilient)

[Watch the talk on YouTube](https://youtu.be/y0ZcloLq-4U).

## Watch the talk

[Engineering Failure-Resilient Systems: Proactive Strategies for Distributed Network Reliability](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Onyebuchi_Mark_Irozuru_engineering_failure_resilient) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

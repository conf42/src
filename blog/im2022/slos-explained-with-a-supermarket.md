# An extra nine can cost ten times more for $900 of value

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/im2022/slos-explained-with-a-supermarket

In short: Ricardo Castro (Anova) at Conf42 Incident Management 2022 on building reliability from metrics up to SLOs, error budgets and burn-rate alerts

Reliability is whatever your users say it is, and chasing nines they never asked for is an expensive hobby. At Conf42 Incident Management 2022, Ricardo Castro, Lead SRE at Anova, builds the full SLO stack step by step - metrics, SLIs, SLOs, error budgets, SLAs, burn-rate alerts and error budget policies - and runs the back-of-the-envelope numbers on why another nine may not be worth it.

It is a structured introduction, a good first SLO talk for a team that keeps hearing the acronyms. Anova works in industrial IoT, ingesting data from industrial sensors and turning it into services customers use to run their infrastructure, so every one of those services has to be reliable.

## What does a supermarket have to do with microservices?

His opening analogy: a supermarket is a microservices architecture. You walk in, shop, pay and leave, but behind that someone placed purchase orders, transported and unloaded stock, filled the shelves and staffed the tills. When paying takes too long, that is latency. When the yoghurt is past its expiry date, that is an error.

He prefers Alex Hidalgo's definition from Implementing Service Level Objectives to the dictionary's: the question is whether the service is doing what its users need it to do, not whether it is behaving well.

## From a metric to a promise

The stack climbs one rung at a time:

- **Metric**: a measurement, nothing more. Memory use, request time in milliseconds, count of HTTP 500s, age of a message arriving at a Kafka cluster.
- **SLI**: turns a metric into a binary good or bad event. A request answered within 200 ms is good; a Kafka message older than five minutes is bad.
- **SLO**: how often the SLI has to be good, over a window. For example, 99% of requests answered within 200 ms over 30 days.
- **SLA**: an SLO with a penalty attached, such as a 30% discount, and usually looser than the internal SLO so you breach the SLO first and still have room before the contract bites.

His tips for good SLOs start with the one to remember if you forget the rest. Ricardo Castro said at Conf42 Incident Management 2022: "always, always and always focus on the users." Users define the reliability of the service.

From there: list critical user journeys, order them by business impact, pick the SLIs that track them, keep it to three or four SLOs for most services, write an SLO document (he shows the template from Google's SRE workbook: authors, approvers, review date, SLIs, rationale, error budget, caveats), and review them periodically.

## How expensive is one more nine?

Three nines of uptime allows about eight hours of downtime a year; four nines cuts that to roughly 52 minutes; five nines leaves about five minutes. His two scenarios for going from three to four nines on a service with $1 million of revenue: the improvement in value is around $900. Then the rule of thumb that each extra nine costs ten times more: if running the service costs $1 million, the extra nine costs around $10 million. Rough numbers, he says, but worth doing before anyone promises five nines in a meeting.

## Alerting on what users feel, before it's too late

Classic threshold alerts (CPU above 80%, too many 500s) don't track the user. Alerting when the SLO itself is breached does, but only once you're already in trouble. Alerting on error budget consumed is better: email at 25% burned, a Slack or Teams message at 50%, PagerDuty or Opsgenie at 75%. That still says nothing about speed, though, and if you'd end the window with budget to spare, you probably don't want the page at all.

Hence burn rate: how fast the error budget is being consumed. A burn rate of one spends the budget exactly over the window; a burn rate of two over a four-week window empties it in two weeks. The final refinement is multi-window, multi-burn-rate alerting: a fast-burn alert for sudden spikes, such as a 2-hour window evaluated every five minutes firing at a burn rate of 10, and a slow-burn alert for steady leaks, such as a 4-hour window firing at a burn rate of 2.

## What happens when the budget runs out?

That gets decided in advance, in an error budget policy. His example: if a service has exceeded its error budget for the preceding four-week window, all changes and releases stop except P0 issues and security fixes until it's back within its SLO, and the team may move from feature work to reliability work depending on the cause. The value is that everyone agreed to it before the incident.

## Why bother

His closing case: SLOs measure reliability through the users' eyes, tie reliability work to business goals, give engineers, product and business people one shared language, and make the reliability-versus-features call a decision instead of an argument.

## Who should watch

Teams starting with SLOs, and anyone who has to explain to leadership why four nines is a budget question. Engineers already running multi-window burn-rate alerts will find it familiar.

He returned to the topic at Conf42 SRE 2022 with [alerting on SLOs and error budget policies](https://www.conf42.com/Site_Reliability_Engineering_2022_Ricardo_Castro_alerting_slos_error_budget_policies). Pair it with [Fred Moyer on SLOs and error budgets at scale](https://www.conf42.com/Observability_2023_Fred_Moyer_slos_error_budgets_scale) and [Jeff Nickoloff on reliability management](https://www.conf42.com/Incident_Management_2022_Jeff_Nickoloff_reliability_management).

[Watch Ricardo Castro's talk](https://www.conf42.com/Incident_Management_2022_Ricardo_Castro_reliability)

[Watch the talk on YouTube](https://youtu.be/Q3raBvmtBy4).

## Watch the talk

[Relia...bility?](https://www.conf42.com/Incident_Management_2022_Ricardo_Castro_reliability) at Conf42 Incident Management 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

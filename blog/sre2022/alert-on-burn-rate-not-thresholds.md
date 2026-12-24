# Alert on how fast the error budget burns, not on CPU

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/sre2022/alert-on-burn-rate-not-thresholds

In short: Ricardo Castro (Anova) at Conf42 Site Reliability Engineering 2022 on going from metric thresholds to multi-window burn-rate alerts and error budget policies

A CPU at 80% at 3am is not an incident if no user notices. Ricardo Castro, Lead SRE at Anova, used his Conf42 Site Reliability Engineering 2022 talk to walk the whole ladder from metric thresholds to multi-window, multi-burn-rate SLO alerts, and then to the part most teams skip: an error budget policy that says in advance what happens when the alert fires.

If you have read the Google SRE workbook chapter on alerting, this is the same progression, explained patiently with good examples. If you haven't, it is one of the clearer half-hour introductions to it.

## Why does an IoT company care?

Anova runs industrial IoT services: data from industrial sensors, processed, stored and fed into machine learning and applications for its customers. Castro gives the (admittedly dated, he says) figures of more than 2,000 customers in more than 80 countries and over a million monitored assets. That is a lot of things that can be quietly unreliable.

He borrows his definition from Alex Hidalgo's *Implementing Service Level Objectives*: a service is reliable if it does what its users need it to do. His warm-up analogy is a supermarket as a microservices architecture, where a half-hour queue at the till is latency and an expired yoghurt is an error.

## From metric to SLA in five steps

The foundations come with concrete examples worth reusing:

- **Metric**: a measurement of an event, such as request duration or how old a message is when it reaches a Kafka cluster.
- **SLI**: a binary good/bad judgement on that event, such as served within 200 ms, not a 500, Kafka message younger than five minutes.
- **SLO**: how often the SLI must be good over a time window, such as 99% of requests within 200 ms over 30 days, or 99.99% of Kafka messages younger than five minutes over 24 hours.
- **Error budget**: 100% minus the SLO.
- **SLA**: an SLO with consequences, like a 30% discount or a fine.

"SLAs are nothing more than an SLO that has consequences when that SLO is not met," Castro said at Conf42 Site Reliability Engineering 2022. SLAs should be looser than SLOs, so a broken SLO still leaves time to fix things before the contract is breached.

## Why each alerting approach falls short

This is the core of the talk. Metric thresholds page you for things users don't feel. Alerting when the SLI drops below the SLO target is better, but by then users are already unhappy.

Alerting on budget consumed is the next step, and Castro shows routing by level: 25% burned sends an email to the team, 50% posts in Microsoft Teams, 75% goes to PagerDuty. The flaw is that it says nothing about speed. If you would still finish the window with budget left, why get woken at 3am?

Burn rate fixes that. A burn rate of one spends the whole budget exactly by the end of the window; a burn rate of two over a four-week window empties it in two weeks. But a single burn-rate check has its own blind spot: evaluate it hourly, and a budget burned in 30 minutes produces no alert at all.

The last rung is multi-window, multi-burn-rate alerting. A fast-burn alert over short five-minute windows at a burn rate of ten catches the catastrophic spike; a slow-burn alert over a 24-hour window, checked every five minutes, at a burn rate of two catches the steady leak.

## The policy is what makes the alert mean something

An alert you trust still needs an agreed response. Castro's error budget policy examples: if the service exceeded its budget over the preceding four weeks, freeze changes and releases except P0 issues and security fixes until it is back within SLO, and possibly move people from features to reliability; if one incident consumes more than 20% of the budget in four weeks, hold a postmortem with at least one P0 action item. He walks through the example policy document from Google's SRE book: authors, reviewers, approvers, revision date, scope, goals and non-goals, what counts as missing the SLO, and outage and escalation policies.

The payoff, as he frames it, is less alert fatigue, a shared language for reliability between engineering and product, and a clear rule for when reliability work beats feature work.

## Who should watch

Teams that have SLOs on a dashboard but still page on CPU. Experienced SLO practitioners can skip to the burn-rate section and the policy document.

## Related Conf42 talks

- Fred Moyer on [SLOs and error budgets at scale](https://www.conf42.com/Observability_2023_Fred_Moyer_slos_error_budgets_scale) at Conf42 Observability 2023.
- Niladri Choudhuri on [SRE anti-patterns](https://www.conf42.com/Site_Reliability_Engineering_2022_Niladri_Choudhuri_sre_antipatterns), also at Conf42 SRE 2022.
- Ricardo Castro again, on [rebranding the operations team as an SRE anti-pattern](https://www.conf42.com/Site_Reliability_Engineering_2023_Ricardo_Castro_antipattern_roadblocks_rebranding_operations_team) at Conf42 SRE 2023.

[Watch Ricardo Castro's talk](https://www.conf42.com/Site_Reliability_Engineering_2022_Ricardo_Castro_alerting_slos_error_budget_policies)

[Watch the talk on YouTube](https://youtu.be/30s_Jsa29M0).

## Watch the talk

[Alerting on SLOs and Error Budget Policies](https://www.conf42.com/Site_Reliability_Engineering_2022_Ricardo_Castro_alerting_slos_error_budget_policies) at Conf42 Site Reliability Engineering 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

# Page on burn rate, not on CPU: SLO alerts that let you sleep

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/devops2023/slo-burn-rate-alerts-3am

In short: Joe Blubaugh (Grafana Labs) at Conf42 DevOps 2023 on SLOs, error budgets and multi-window burn-rate alerts that only page for real user pain

If your pager goes off because CPU is high while checkout works fine, your alerts are measuring the wrong thing. At Conf42 DevOps 2023, Joe Blubaugh, Principal Software Engineer at Grafana Labs, argues that service level objectives are the cure for noisy on-call: alert on the symptoms users feel, measure how fast you are spending your error budget, and only wake someone when that spend is fast enough to matter.

Blubaugh has spent ten years building and running distributed systems at Google, Twitter and startups, and he describes his relationship with on-call as love/hate. The talk is short, practical and ends with a table you can paste straight into your alerting rules.

## Why is bad on-call a retention problem?

He opens with burnout, citing a figure that 75% of software engineers show symptoms of it. The causes he lists (unclear expectations, lack of autonomy, inability to unplug, inability to ship) map almost one-to-one onto bad on-call: nobody knows who owns the alert, you get paged at 3am for minor things, and you spend the day firefighting instead of committing code. People quit, and the institutional knowledge walks out with them. As he puts it, "No matter how good your system documentation is, you can't recover from huge turnover."

A good on-call shift, in his framing, has the right people on call for the right systems, and every alert is meaningful and actionable.

## What goes into an indicator?

A service level is about the quality of service a system gives its users, not about a single microservice. You build an indicator in three steps: a prose question (can users sign in?), the metric that answers it (a `login_requests_count` counter), and some math that turns it into a number between 0 and 1, such as non-5xx requests over all requests in a PromQL ratio. Common shapes are ratios (successful over total requests), thresholds (backup throughput over 40 Gbps) and percentiles (p99 latency under 500ms).

## How strict should the objective be?

Less strict than your VP of engineering wants. His downtime table makes the point: 99% over 7 days allows 1 hour 41 minutes of total downtime, 99.9% over 28 days allows 40 minutes, and five nines over 28 days leaves you 25 seconds. His advice is to look at the last few months of the indicator, pick a target you already roughly meet, leave a safety margin and tighten later. A blanket top-down rule that every service must hit 99% sabotages a team on day one, before anyone knows how the system actually performs.

## Alerting is triage, not maintenance

The core of the talk is the split between symptoms and causes. Pods running out of memory is a cause; checkout being broken is a symptom. Causes belong in regular system check-ups during working hours. Symptoms are what should page. "Alerting is not about maintaining systems," Blubaugh said at Conf42 DevOps 2023, and then the line that gives the talk its title: "You shouldn't be getting up at three in the morning for maintenance tasks. You should be getting up at three in the morning when something is broken."

## Burn rate, with two windows

Treat the objective as a budget and errors as spending, like a startup's cash burn. He sorts burn into four buckets: sustained high or transient extremely high burn should wake you; sustained moderate burn is for the morning, but must be prioritised; sustained low burn is check-up work; transient moderate blips should not alert at all, because big systems always have a switch being replaced somewhere.

To avoid paging too early or too late, each alert checks the burn rate over a short and a long window at once. The long window stops brief spikes from paging; the short one makes the alert resolve quickly once things recover. His severity table:

| Short window | Long window | Burn rate | Severity |
|---|---|---|---|
| 5 minutes | 1 hour | 14.4x budget | urgent |
| 30 minutes | 6 hours | 6x budget | high |
| 2 hours | 1 day | 3x budget | moderate |
| 6 hours | 3 days | 1x budget | low |

## Who should watch

Teams whose pager is mostly noise, and anyone about to introduce SLOs and wondering where to start. It is an introduction, not a tour of tooling, and it is about 20 minutes well spent before you rewrite your alert rules.

## Related Conf42 talks

- Fred Moyer on [SLOs and error budgets at scale](https://www.conf42.com/Observability_2023_Fred_Moyer_slos_error_budgets_scale) at Conf42 Observability 2023.
- Einat Mahat on [effective on-call practices](https://www.conf42.com/Incident_Management_2023_Einat_Mahat_oncall_heroes_effective_practices) at Conf42 Incident Management 2023.
- Sylvain Kalache on [health checks for your team](https://www.conf42.com/Observability_2026_Sylvain_Kalache_burnout_oncall_sre) at Conf42 Observability 2026.

[Watch Joe Blubaugh's talk](https://www.conf42.com/DevOps_2023_Joe_Blubaugh_bed_less_slo)

[Watch the talk on YouTube](https://youtu.be/LpOskhXZMWQ).

## Watch the talk

[Don't get out of bed for anything less than an SLO](https://www.conf42.com/DevOps_2023_Joe_Blubaugh_bed_less_slo) at Conf42 DevOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

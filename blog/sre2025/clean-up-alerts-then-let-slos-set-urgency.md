# Clean up your alerts first, then let SLOs decide what wakes you

Conf42 Blog, 2026-11-29. https://www.conf42.com/blog/sre2025/clean-up-alerts-then-let-slos-set-urgency

In short: Mandi Walls of PagerDuty at Conf42 SRE 2025 on cutting alert fatigue. Delete junk alerts, route the rest, and page on error budget, not every 500.

One 500 error out of 10,000 requests should not wake anyone at 3am. At Conf42 SRE 2025, Mandi Walls, DevOps advocate at PagerDuty, makes the case that alert fatigue is solved in two passes: first a ruthless cleanup of alerts that were never worth a page, then SLOs and error budgets to decide when the remaining signals become urgent. Apart from a pointer to PagerDuty's community forum and one product setting, the talk is vendor-neutral.

## What fatigue costs

Walls defines alerts narrowly: real-time notifications that reach a human and should need action now. Too many of them and you get the familiar list: slower response, missed alerts (the ninth one that looked like the other eight but was not), ignored false positives, stress and burnout, lower productivity, and incident reviews that never get written because nobody has time. She notes that people about to join on-call worry most about exactly this: how often they will be pulled away from work, and from sleep.

## Six kinds of alert to delete or demote

Before any SLO work, the baseline cleanup:

- **Success notifications**: unless you truly need to know in real time, send them to chat, not the pager. As she puts it, "get your dopamine hit on Instagram" or somewhere else, not from your monitoring.
- **Non-actionable alerts**: chronic issues the responder cannot fix. Track them as a metric and use the trend to win engineering time from product managers.
- **Misrouted alerts**: if your team has no access to fix it, have the conversation with the team that does.
- **Low urgency**: route to a channel, a ticket, or a low-urgency queue that a "goalie" triages each morning. In PagerDuty you can make low-urgency alerts skip SMS and push.
- **Features nobody uses**: lower the urgency and revisit it.
- **Broken alerts**: if the code changed and the monitor no longer reflects it, disable it.

Her suggested mechanism is an alert cleanup sprint: sort by frequency, start with the ten noisiest, and for each one ask whether it is actionable, urgent and telling you something about service performance. Then check that what remains is readable from its first line, because a list of incidents with identical opening lines hides the one that matters. She also explains why SMS will not carry more detail: country-by-country rules push global senders to the lowest common denominator.

## Error budgets are permission to wait

With the junk gone, SLOs handle what is left. SLOs are the team's goals for production metrics, set inside whatever SLA the lawyers signed, and based on what users actually care about. The magic, in her framing, is that they let you absorb some failures before anyone's phone lights up. A single isolated error on a busy service can be recorded as low urgency, and escalate to high urgency only when a cluster of them starts eating the budget. If your SLO is 95% success, you might start paging at 97% rather than at the first failure. That cuts volume and sets urgency in one move.

## Who should watch

Team leads with a noisy rotation, new on-call engineers, and anyone who needs arguments for a cleanup sprint. Her line for managers: more than a handful of major alerts in a week-long shift means you are drowning people. Resources she points to include the SLO chapter of the Google SRE workbook and Nobl9's material, which PagerDuty uses for its own SLOs.

## Related Conf42 talks

- Ricardo Castro on [alerting on SLOs with error budget policies](https://www.conf42.com/Site_Reliability_Engineering_2022_Ricardo_Castro_alerting_slos_error_budget_policies) at Conf42 SRE 2022.
- Birol Yildiz on [cutting alert noise with AIOps](https://www.conf42.com/DevSecOps_2024_Birol_Yildiz_aiops_alert_noise).
- Julie Gunderson and Mandi Walls on [trauma in production, SLOs and chaos engineering](https://www.conf42.com/Site_Reliability_Engineering_2021_Julie_Gunderson_Mandi_Walls_trauma_production_SLOs_chaos_engineeri).

[Watch Mandi Walls's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Mandi_Walls_tackling_alert_fatigue)

[Watch the talk on YouTube](https://youtu.be/zhtMiZUKDQ8).

## Watch the talk

[Tackling Alert Fatigue with SLOs](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Mandi_Walls_tackling_alert_fatigue) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

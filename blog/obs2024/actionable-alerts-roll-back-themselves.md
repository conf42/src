# An actionable alert can roll back the deploy before anyone wakes up

Conf42 Blog, 2026-12-13. https://www.conf42.com/blog/obs2024/actionable-alerts-roll-back-themselves

In short: Leonid Yankulin (Google) at Conf42 Observability 2024 on designing alerts by when, what and how, then automating the response with Pub/Sub

The oldest playbook in operations is restart it, and it rarely needs a human at 3am. At Conf42 Observability 2024, Leonid Yankulin, Senior Developer Relations Engineer at Google Cloud, takes alerts apart into three components (when, what and how), shows which alerts are good enough to automate, and finishes with a live demo where an error-rate alert on a Cloud Function triggers its own rollback through Pub/Sub and Cloud Build.

The title is Latin for forewarned is forearmed. The talk is a practical one about alert design, and the demo is Google Cloud, though he notes most providers can do the same.

## Why do alerts stop working?

Leonid's starting point is alert overload. Teams flooded with alerts respond slower and burn out, so they lower priorities, auto-open tickets, and many of those tickets end up abandoned, adding to the team's technical debt. An alert that cries wolf too often ends up like the shepherd boy.

He wants alerts to be efficient, which for him means three components each done well.

## When: alert on what users feel

Start from the end: what problem does this alert discover, and does it affect users? Prefer metrics that reflect user experience over resource metrics, and when unsure, reach for the golden signals: latency, traffic, errors and saturation. Consider the rate of deterioration rather than only a threshold. And always require the condition to hold for a period. Latency touching 10 seconds once fires on harmless one-off delays; average latency at 10 seconds over two minutes says the system really is slow.

## What: ship the context with the page

An alert saying CPU is above 90% for five minutes is hard to act on. The same alert with a link to a dashboard of the processes eating that CPU is much faster to fix. Capture as much context and metadata as you can, and attach playbooks and team chats. His key point: "information that is easy to obtain during the alert is often very hard or even impossible to discover when it is time to respond to the notification", Leonid said at Conf42 Observability 2024. An alert with enough information for an efficient response is what he calls actionable.

## How: delivery you can audit

The notification method has to deliver reliably despite delays, support an escalation path when a notification fails or nobody responds in time, carry all the alert data, and keep an audit trail for the postmortem. One alert can use several channels with a format suited to each.

## When can the response be automated?

Raising an alert is already automated, and a notification that opens a ticket is already an automated response. With an actionable alert, the on-call steps of identify the cause, find the playbook and execute it collapse into one, because the playbook travels with the alert. So the only question left is whether a machine could execute it.

His test has three parts: the alert is actionable, the cause is deterministic from the captured information, and the response needs no human decision. An ambiguous cause or a judgement call means no. Arguments like high-priority alerts deserve a human shouldn't decide it. For automation the components tighten: alert on individual resources rather than whole services, capture all resource metadata and the condition details, and use a resilient, asynchronous channel with a parseable format like JSON.

## The demo: a Cloud Function that rolls itself back

The app is a small Go Cloud Function that answers `/ping` with 200 and anything else with 204. The alert condition, shown in Monitoring Query Language and then in PromQL, which Cloud Monitoring also supports, tracks the ratio of non-ok executions to all executions over one-minute windows and fires above 20%. Assume the alert is enabled on every deploy, so the fastest mitigation is rolling back to the previous version.

Run through the test: the app and the resource are the same thing, the cause (the new version throws too many errors) is deterministic, and rollback needs no human. So Leonid adds a Pub/Sub notification channel next to the email one, creates a Cloud Build trigger subscribed to that topic, and deploys a version that answers every request with 400. The incident opens once the aggregated metrics catch up, the Cloud Build job redeploys the previous version, and when the error ratio drops back under the threshold Cloud Monitoring closes the incident itself. You only need the cause of the alert to mitigate, he notes, not the root cause.

## Who should watch

On-call engineers drowning in pages, and platform teams deciding which alerts could become runbooks a machine executes. The Google Cloud demo translates to any provider with alert webhooks or a message queue.

## Related Conf42 talks

- Mandi Walls on [tackling alert fatigue](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Mandi_Walls_tackling_alert_fatigue) at Conf42 SRE 2025.
- Ricardo Castro on [alerting with SLOs and error budget policies](https://www.conf42.com/Site_Reliability_Engineering_2022_Ricardo_Castro_alerting_slos_error_budget_policies).
- Birol Yildiz on [cutting alert noise with AIOps](https://www.conf42.com/DevSecOps_2024_Birol_Yildiz_aiops_alert_noise).

[Watch Leonid Yankulin's talk](https://www.conf42.com/Observability_2024_Leonid_Yankulin_actionable_alerts_fix)

[Watch the talk on YouTube](https://youtu.be/sL1YCk2ArTM).

## Watch the talk

[Praemonitus praemunitus: use actionable alerts to fix problems quickly](https://www.conf42.com/Observability_2024_Leonid_Yankulin_actionable_alerts_fix) at Conf42 Observability 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

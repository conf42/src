# IT operations moving from reactive to predictive, tool by tool

Conf42 Blog, 2026-12-02. https://www.conf42.com/blog/golang2025/monitoring-to-aiops-reactive-to-predictive

In short: Incident management engineer Jugnu Misal at Conf42 Golang 2025 on Prometheus, Nagios, Datadog and AIOps, and how to roll out automation in stages.

Most incident timelines start with a customer noticing first. At Conf42 Golang 2025, Jugnu Misal, an incident management engineer, gave a compact tour of how operations teams move from reacting after failure, to catching problems early, to predicting them, and which tools carry each step: Prometheus, Nagios, Datadog and AIOps platforms.

It is a short introductory talk, good for someone new to operations or for a manager who needs the vocabulary. It does not touch Go itself.

## Three eras of ops

The framing is a ladder. Reactive teams fix things after they break, with long downtime. Proactive teams use monitoring to spot failures early. Predictive teams use AI-driven analytics to forecast failures before users feel them. Jugnu's argument is that each rung depends on the one below: you cannot predict what you do not measure.

## Pick monitoring tools for the environment you have

He pairs the two classic monitors with the environments they suit. Prometheus does precise metric collection and alerting and fits dynamic cloud environments. Nagios, with its long-lived plugin ecosystem, is strong for broad infrastructure oversight. Datadog is the observability layer for multi-cloud and hybrid estates, with one view across infrastructure, applications and logs, from code-level tracing to AI-assisted log analysis.

The figures in the talk, such as cutting manual interventions by 78% and reaching five-nines availability, come from the studies and deployments he cites rather than from a measured case shown on screen.

## AIOps learns from the incidents you already had

The AIOps section is the most interesting. Instead of waiting for an alert, tools continuously analyse patterns, detect anomalies and trigger automated remediation, so routine failures heal themselves and fewer things get escalated to a human. The machine learning part matters because the models adapt with each incident and get more accurate over time. Anyone who has been woken up by the same flapping alert three nights in a row will see the appeal.

## Build a home lab before you automate production

A nice, practical aside: Jugnu recommends home labs as a risk-free place to learn these tools, try configurations and simulate real incidents. If you want to understand alert fatigue, break your own Raspberry Pi cluster first.

## Roll it out in five steps

The closing method is sensible and reusable:

1. Audit current monitoring to find the gaps.
2. Select tools that match the business needs.
3. Pilot before a full rollout.
4. Integrate so data flows across platforms.
5. Keep optimising based on what the metrics tell you.

## Who should watch

People early in an SRE, ops or incident management career, or anyone choosing between these tools for the first time. Seasoned SREs will know the material; it is a crisp primer, not an implementation guide.

## Related Conf42 talks

- [Samuel Arogbonlo on exposing log metrics to Prometheus](https://www.conf42.com/Site_Reliability_Engineering_2022_Samuel_Arogbonlo_logmetrics_prometheus) with best practices.
- [Birol Yildiz on AIOps approaches to reduce alert noise](https://www.conf42.com/DevSecOps_2024_Birol_Yildiz_aiops_alert_noise).
- [Israel Heringer on setting up reliable monitoring and alerts for cloud applications](https://www.conf42.com/Cloud_Native_2024_Israel_Heringer_reliable_monitoring_alerts).

[Watch Jugnu Misal's talk](https://www.conf42.com/Golang_2025_Jugnu_Misal_automation_monitoring_operations)

[Watch the talk on YouTube](https://youtu.be/mSuiG_ybg_8).

## Watch the talk

[Mastering Automation and Monitoring for Optimized IT Operations](https://www.conf42.com/Golang_2025_Jugnu_Misal_automation_monitoring_operations) at Conf42 Golang 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

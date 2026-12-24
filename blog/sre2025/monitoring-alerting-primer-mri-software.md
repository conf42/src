# A monitoring and alerting primer, from triggers to escalation

Conf42 Blog, 2026-12-01. https://www.conf42.com/blog/sre2025/monitoring-alerting-primer-mri-software

In short: Rishabh Srivastava of MRI Software at Conf42 SRE 2025 gives a first-principles tour of monitoring, alerting, escalation policies and the tools behind them.

If someone on your team keeps asking what the difference is between monitoring and alerting, send them this one. At Conf42 Site Reliability Engineering (SRE) 2025, Rishabh Srivastava, Manager of Technical Delivery and Integrations at MRI Software, gave a structured primer on both: what to watch, how alerts should be built, and why a badly tuned alert system can be worse than none.

It is a 101 talk and it behaves like one: definitions first, then components, then tools, then a worked scenario. That is a feature if you are onboarding people.

## Failures have real-world blast radius

Srivastava opens with a gallery of famous failures to establish stakes: the Knight Capital trading algorithm failure in 2012, the 2021 AWS outage, the 2003 North American blackout, the Colonial Pipeline attack and the 2017 Equifax breach. The list spans finance, infrastructure and security on purpose. The point is that "system reliability" is not a cloud-team concern; it shows up in fuel supply and bank balances.

## Monitoring watches, alerting interrupts

The core of the talk is a clean decomposition.

Monitoring has three components: data collection (logs, metrics and events), analysis (finding patterns and anomalies) and visualisation (dashboards and reports). He splits it into four areas: infrastructure (CPU, disk), application performance (response times, database queries), network (latency, packet loss) and security (anomaly and intrusion detection).

Alerting also has three: triggers (the conditions), notification channels (email, SMS, Slack, PagerDuty) and escalation policies (what happens when nobody acknowledges). That last one is the piece junior teams most often forget. An alert that nobody acknowledges and that never escalates is a log line with ambitions.

## The four ways alerting goes wrong

The most useful slide lists the failure modes of a poor alerting system:

- **Too many alerts,** leading to alert fatigue and ignored critical pages.
- **False positives and false negatives,** one wasting responders' time, the other hiding real issues.
- **Alerts without context,** forcing extra investigation before anyone can act.
- **Delayed responses,** turning minor issues into outages.

His fixes are the standard, correct ones: tune thresholds carefully, run structured on-call rotations to prevent burnout, use ML-based anomaly detection to cut false positives, and make sure logs and metrics give enough context to diagnose quickly. He also frames it as a five-step loop that ends with continuously refining alert rules, which is the step most teams skip after the initial setup.

## Tools and a dashboard walk-through

There is a quick survey of the usual suspects: Prometheus and Grafana on the open source side, Datadog and New Relic as commercial platforms, AWS CloudWatch, Azure Monitor and Google Cloud's operations suite from the providers, and PagerDuty, Opsgenie, Slack, VictorOps and Microsoft Teams for incident routing. The selection advice is sensible: match team expertise, budget and integration needs.

He finishes with an illustrative e-commerce holiday-sale scenario (no monitoring, slow pages, abandoned carts; then real-time tracking and anomaly detection) and a tour of an Azure Monitor dashboard for a retail app, reading out usage, failed requests, server response time and browser page load. The closing advice is worth keeping: when you move from a monolith to microservices, your monitoring has to start tracking inter-service communication too.

## Who should watch

New SREs, developers joining an on-call rotation for the first time, and managers who need shared vocabulary with their ops team. Experienced practitioners will recognise every slide; the failure-mode list is still a good checklist for your next alert review.

## Related Conf42 talks

- [Praemonitus praemunitus: use actionable alerts to fix problems quickly](https://www.conf42.com/Observability_2024_Leonid_Yankulin_actionable_alerts_fix) by Leonid Yankulin goes deeper on what makes an alert actionable.
- [Alerting on SLOs and Error Budget Policies](https://www.conf42.com/Site_Reliability_Engineering_2022_Ricardo_Castro_alerting_slos_error_budget_policies) by Ricardo Castro is the natural next step beyond threshold alerts.
- [Incident Response, Incident Management, and Alerts: where they fit in CloudOps](https://www.conf42.com/Site_Reliability_Engineering_2021_Chris_Riley_incident_response_incident_management_alerts_CloudOps) by Chris Riley connects alerting to what happens after the page.

[Watch Rishabh Srivastava's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Rishabh_Srivastava_mastering_monitoring_alerting)

[Watch the talk on YouTube](https://youtu.be/EjA3HujI3dI).

## Watch the talk

[Mastering Monitoring and Alerting: The Key to Seamless System Performance](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Rishabh_Srivastava_mastering_monitoring_alerting) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

# If your monitoring dies at 2am, does anyone get paged?

Conf42 Blog, 2026-12-10. https://www.conf42.com/blog/im2024/who-monitors-your-monitoring

In short: Mathias Palmersheim (VictoriaMetrics) at Conf42 Incident Management 2024 on monitoring your monitoring, from heartbeats to a second isolated system

The quietest night on call might be the one where the alerting stack is down. Mathias Palmersheim, a solutions engineer at VictoriaMetrics, used his Conf42 Incident Management 2024 talk on that philosophical question and its practical answer: a second monitoring system that watches only the first, isolated from it in every way you can manage, plus cheap stopgaps if you cannot get one approved.

It is a short, opinionated talk from a self-described observability nerd (his office ran a betting pool on whether he would talk about observability for an entire first date). He works for a monitoring vendor, and the top option in his list is a paid service his company sells, but most of the talk is vendor-neutral.

## How did he get here?

His first IT job was IT manager at a factory with no monitoring. The alerting system was users walking into his office to say an application was down and the outage was costing the company tens of thousands of dollars an hour. Monitoring fixed that, but alerts arrived by email next to notes about which car park to use, so every message carried the same jolt of stress.

The fix was a dedicated noisy notification channel allowed to override Do Not Disturb, with a named person responsible for each incident instead of a shout into the room. His bar for what earns that channel: life, liberty or property. Physical harm, compliance trouble that brings in the government, or losses above a cost threshold. Anything else can wait for morning.

## Why is two monitoring systems the sweet spot?

Then came the question in the title. A monitoring of monitoring system (MoM, in his slides) watches only the primary, and the primary treats the MoM as just another application. Of course the MoM can fail too, and adding a third and fourth buys more nines along with more cost and more knowledge to maintain. "So usually the sweet spot is two," Mathias Palmersheim said at Conf42 Incident Management 2024.

The catch is isolation. Two copies of the same tool, same version, same region and same infrastructure-as-code inventory will fail together. His checklist:

- Different notification services, because notification services are apps and apps fail.
- Different infrastructure providers, or at least different regions and separate deployments.
- Different humans. Not because your team is careless, but because different groups of people rarely make the same mistake at the same time.
- Change management that forbids upgrading or reconfiguring both systems at once, since upgrades and config changes are a frequent cause of outages.

The minimum the MoM must do is health checks: cheap to store, easy to set up. The cost is context. With only up/down checks, the outage itself is your first signal, and mean time to resolution grows because you diagnose and fix at once. His recommendation is to treat the MoM like any other important application, with dashboards, runbooks and preventive alerts.

## What if you cannot get a second system approved?

He ranks the options from quick and dirty upwards.

**Heartbeats.** One system pings another and an alert fires when the pings stop. Examples are ANag with Nagios, and self-hosted Grafana OnCall reporting to a Grafana Cloud account. Simple, but there is little context, a phone losing LTE produces false positives, and it does not always assign a person to the incident.

**Vendor status pages.** If your monitoring is a cloud service, subscribe to the vendor's status page, and hope they do not host it themselves. Easy to set up, but the notifications are usually quiet ones like email, and it does nothing for self-hosted stacks.

**Health check services.** Self-hosted Uptime Kuma or a cloud service. These do hook into noisy notifications, but you either expose your monitoring to the outside (a conversation with security) or run an agent to beacon out. Configure them to look for a string in the response, because a 200 with a valid certificate can still say unhealthy in the body.

**Two independent systems**, done properly, then **buying a cloud service** to watch your self-hosted stack (or an on-prem system to watch the cloud one), which gets you different humans and different upstream vendors almost for free. He points out that a cloud bill for monitoring one application is small, especially when observability people who know relabeling rules and streaming aggregation run it. Top of the list is a **dedicated MoM service** with humans who reach out alongside the alert. VictoriaMetrics offers one in some enterprise plans, and he is upfront that it is the most expensive option.

Whatever you build, test it: break the MoM on purpose, check that the primary pages you, and have someone watch the primary's dashboards during the test to find hidden dependencies between the two.

## Who should watch

Anyone running a self-hosted Prometheus-style stack who has never asked what pages them when it dies, and platform teams writing the case for a second system to their manager. It is short, and the isolation checklist alone is worth the time.

## Related Conf42 talks

- Rob Quiros on [an architecture that frees responders from false positives](https://www.conf42.com/Incident_Management_2024_Rob_Quiros_39_architecture_false_positives) at the same event.
- Tom Granot on [the on-call developer](https://www.conf42.com/Cloud_Native_2021_Tom_Granot_on_call_developer) at Conf42 Cloud Native 2021.
- Sylvain Kalache on [burnout and on-call for SREs](https://www.conf42.com/Observability_2026_Sylvain_Kalache_burnout_oncall_sre) at Conf42 Observability 2026.

[Watch Mathias Palmersheim's talk](https://www.conf42.com/Incident_Management_2024_Mathias_Palmersheim_27_monitoring_monitoring_how)

[Watch the talk on YouTube](https://youtu.be/gewW_PZ-_Ug).

## Watch the talk

[How to Monitor your Monitoring](https://www.conf42.com/Incident_Management_2024_Mathias_Palmersheim_27_monitoring_monitoring_how) at Conf42 Incident Management 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

# Monitoring has its own overhead, so budget for it

Conf42 Blog, 2026-12-01. https://www.conf42.com/blog/sre2025/monitoring-has-overhead-budget-it

In short: Sanjeev Kumar of Delta Dental at Conf42 SRE 2025 compares Prometheus, Datadog and New Relic, and measures what monitoring itself costs in CPU and cloud spend.

Your monitoring stack is also a workload, and it has a bill. At Conf42 Site Reliability Engineering (SRE) 2025, Sanjeev Kumar, a DevOps Specialist at Delta Dental Insurance, compared Prometheus, Datadog and New Relic across AWS, Azure and Google Cloud, and stood out from the usual monitoring talk by putting numbers on the other side of the ledger: how much CPU and money the monitoring itself consumed.

That trade-off slide is the reason to watch. The rest is a solid, compact guide to actionable alerting.

## Three tools, three clouds, one real workload

Kumar evaluated three tools with distinct roles. Prometheus as the open source, metrics-based option that fits containerised environments like Kubernetes. Datadog as the SaaS platform with broad cloud integrations and strong dashboards. New Relic for application performance monitoring and user experience tracking.

Beyond simulated environments, the tools were also deployed at a health insurance company running on Microsoft Azure, under real load such as traffic spikes during claims processing and compliance-driven applications. He tracked four factors: latency, throughput, CPU and memory use, and operational cost. Putting cost on the same list as latency is the quiet insight here.

## The gains, and the tax

On the gains side, the talk reports AWS latency dropping from 100 ms to 80 ms and Azure throughput rising from 1,900 to 2,400 requests per second after integrating Datadog and New Relic, with downtime down by around 15% across platforms. Kumar's comment is fair: these look modest, but on high-traffic, regulated systems a few milliseconds and a few points of uptime are what users and auditors notice.

Then the tax. CPU usage went up by 5 to 8% across platforms once monitoring was integrated, because the agents collect and process a lot of data in real time. Operational cost rose by about 12% on average, counting both tool fees and the extra cloud resources to run them.

His conclusion is not to monitor less but to monitor deliberately:

- Skip full-stack monitoring where application-level insight is enough.
- Tune collection intervals. Ask whether you need a metric every second or whether five minutes will do.
- Track the critical KPIs instead of everything.

Blindly switching on every feature, he warns, leads to wasted resources and unexpected bills. Anyone who has opened a surprise observability invoice will nod here.

## Alerts should guide, not overwhelm

The alerting section is short and practical. Do not page when CPU crosses 50%; page when it stays above 90% for a sustained period. Use dynamic baselines (Datadog and New Relic can learn what normal looks like) and alert on significant deviation. Group related alerts so responders see the incident, not a pile of symptoms. Route alerts to the right team with context, and plug them into incident workflows through PagerDuty, Slack or ServiceNow.

His last best practice is the one most teams skip: review alerts regularly, because what was critical six months ago might not be today.

## Who should watch

Teams choosing between Prometheus, Datadog and New Relic, and anyone who has to justify an observability budget to finance. It is a short talk, and the evaluation is summarised rather than shown in detail, but the overhead numbers are a useful counterweight to vendor slides that only show the upside.

## Related Conf42 talks

- [How to set up reliable monitoring and alerts for cloud applications](https://www.conf42.com/Cloud_Native_2024_Israel_Heringer_reliable_monitoring_alerts) by Israel Heringer covers the setup side step by step.
- [Unified Multi-Cloud Monitoring](https://www.conf42.com/Cloud_Native_2025_Arun_Pandiyan_Perumal_monitoring_multicloud_observability) by Arun Pandiyan Perumal tackles the same three-cloud problem from the architecture angle.
- [Monitoring Microservices The Right Way](https://www.conf42.com/Cloud_Native_2021_Dotan_Horovits_monitoring_microservices) by Dotan Horovits is a good open source companion to the Prometheus part.

[Watch Sanjeev Kumar's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Sanjeev_Kumar_monitoring_alerting)

[Watch the talk on YouTube](https://youtu.be/B5hBWUTyGYo).

## Watch the talk

[Ensuring IT Infrastructure Reliability Through Robust Monitoring and Actionable Alerting](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Sanjeev_Kumar_monitoring_alerting) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

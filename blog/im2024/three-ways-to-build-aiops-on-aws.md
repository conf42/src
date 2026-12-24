# Three ways to build AIOps on AWS, from flip-a-switch to DIY

Conf42 Blog, 2026-12-11. https://www.conf42.com/blog/im2024/three-ways-to-build-aiops-on-aws

In short: Indika Wimalasuriya (Virtusa) at Conf42 Incident Management 2024 compares CloudWatch, a data lake with SageMaker, and DevOps Guru for AIOps on AWS

Static thresholds assume your system behaves the same at 3am on a Sunday as at noon on Black Friday. At Conf42 Incident Management 2024, Indika Wimalasuriya, Associate Director and Senior Systems Engineering Manager at Virtusa and an AWS Community Builder in cloud operations, laid out three ways to replace them with AIOps on AWS: lean on CloudWatch's built-in anomaly detection, build your own data lake with SageMaker models on top, or switch on DevOps Guru and let it baseline the account. Each trades effort for control in a different place.

## Why are incidents going up, not down?

He opens with a puzzle. The State of Digital Operations study for 2024 found a 13% year-over-year increase in customer-facing incidents, despite everything the industry has learned. His explanation is the shift from monoliths to microservices, on-prem to cloud, servers to serverless: more data sources, more data, and an exponential rise in failure scenarios through dependencies.

The OpsRamp AIOps study he cites says what enterprises want from AIOps: 58% see anomaly detection as a key benefit, about 60% want less noise and more accurate data, around 51% want better root cause analysis and a similar share better dependency understanding, and half want lower MTTR. Thresholds, he argues, are never static; what you need is a baseline and an alert when it is breached.

## Eliminate, detect, resolve

His model of AIOps has three jobs. First, predictive maintenance: catch the small, not-yet-impactful behaviour changes before they snowball into an outage. "There's nothing great about picking something after it has happened," Indika Wimalasuriya said at Conf42 Incident Management 2024. Second, being realistic that some incidents will get through, detect them fast with intelligent alerting. Third, resolve them quickly, ideally with self-healing.

## Approach one - use what CloudWatch already does

The observability-based approach is the easiest. Instrument with the CloudWatch agent and OpenTelemetry for metrics, logs and traces, then build on CloudWatch's stack: dashboards, SLOs, Container Insights, Lambda Insights, Logs Insights, Application Signals, CloudWatch RUM and synthetic tests. The AIOps payload is metric anomaly detection (most alerting is metric-based), log anomaly detection for new errors and spikes, Application Signals using ML to spot behaviour changes, and natural-language query generation. If you have built observability properly, he says, these native features give a solid AIOps platform without much extra work.

## Approach two - your own data lake and models

The data lake approach is the opposite end. Land all telemetry in Amazon S3 (logs, metrics, traces, events, plus ITSM data), stream it with Amazon Kinesis Data Firehose or move it with AWS Glue, govern it with AWS Lake Formation, process it on Amazon EMR or Glue, and train anomaly detection and forecasting models in Amazon SageMaker. Amazon Lookout for Metrics can help, and results go to QuickSight and back to CloudWatch.

He is frank about the trade. You get control over what data you ship, strong governance and models tuned to your domain. You also need subject matter experts and time. This is the option for teams whose needs outgrow the defaults, not a weekend project.

## Approach three - turn on DevOps Guru

Amazon DevOps Guru is the managed middle: pick the coverage, connect sources such as CloudWatch, AWS Config and X-Ray, and it baselines normal behaviour across the account and raises insights when something deviates. He lists anomaly detection across metrics and logs, root cause analysis that correlates related problems to cut noise, resource optimisation suggestions, database monitoring, capacity forecasting, cross-service correlation, Lambda coverage, and security and compliance support, with remediation built on top. The heavy lifting is AWS's, which is precisely its appeal.

## How do you know AIOps worked?

His closing strategies are practical: set a clear goal (often the missing piece), feed in observability, ITSM, wiki and Confluence knowledge, bring operations and other teams to the table, automate the actions behind intelligent alerts, and train people so AIOps fits the team. Measure success in customer terms first (NPS, availability, reliability), then MTTD, MTTR, MTBF and the percentage of incidents that self-heal, and finally in DORA terms: shorter lead time for change and a lower change failure rate, because teams stop firefighting.

## Who should watch

SREs and platform teams running on AWS who need to choose between built-in, managed and custom AIOps, and managers who want a success-metrics checklist before funding one. It is an architecture comparison without a live demo.

## Related Conf42 talks

- Indika Wimalasuriya on [AIOps for resilience on AWS](https://www.conf42.com/DevSecOps_2024_Indika_Wimalasuriya_aiops_resilience_aws) at Conf42 DevSecOps 2024.
- Birol Yildiz on [cutting alert noise with AIOps](https://www.conf42.com/DevSecOps_2024_Birol_Yildiz_aiops_alert_noise) at Conf42 DevSecOps 2024.
- Michele Dodic on [chaos experiments under the lens of AIOps](https://www.conf42.com/Chaos_Engineering_2022_Michele_Dodic_chaos_experiments_under_the_lens_of_aiops) at Conf42 Chaos Engineering 2022.

[Watch Indika Wimalasuriya's talk](https://www.conf42.com/Incident_Management_2024_Indika_Wimalasuriya_17_aiops_aws_maintenance)

[Watch the talk on YouTube](https://youtu.be/epqqs-fRxb0).

## Watch the talk

[AIOps in AWS: Choosing the Best Approach for Predictive Maintenance](https://www.conf42.com/Incident_Management_2024_Indika_Wimalasuriya_17_aiops_aws_maintenance) at Conf42 Incident Management 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

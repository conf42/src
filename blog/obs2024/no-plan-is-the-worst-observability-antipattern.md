# The worst observability anti-pattern is not having a plan

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/obs2024/no-plan-is-the-worst-observability-antipattern

In short: Indika Wimalasuriya (Virtusa) at Conf42 Observability 2024 maps log, metric and trace anti-patterns to AWS services, and names the missing plan as the worst

Two thirds of organisations run between two and five monitoring or observability tools, and almost a quarter still breached a contractual SLA in the last year. Indika Wimalasuriya, Associate Director and Senior Systems Engineering Manager at Virtusa, opens his Conf42 Observability 2024 talk with those Catchpoint SRE Report 2024 numbers, then walks pillar by pillar through the anti-patterns that make more tools fail to buy more reliability, and the AWS service he would reach for against each one.

Honest scope: this is a talk by an AWS Community Builder about why AWS is "your ally or the best friend" in observability. It is a catalogue and a mapping, not a demo.

## Why do more tools not mean fewer breaches?

The survey slide sets the puzzle. 64% of organisations say they should monitor endpoints even outside their physical control, 44% say learning from incidents has the most room for improvement, 24% breached a contractual SLA in the last 12 months, and 66% already use two to five tools. His reading: everyone agrees observability matters and failures are normal, yet the tooling keeps piling up without the results. "So something is not working," as he puts it.

The cause, in his telling, is the usual trio of microservices, cloud and the shift from predefined monitoring to observing unknowns. More data sources, more data, more failure points, and the unknowns surface "in the most unexpected times".

## Logs: too many, not structured

The first anti-pattern is excessive, unstructured logging that turns into noise. His answer is centralising in Amazon CloudWatch (with CloudTrail), and leaning on newer CloudWatch features he names in the talk: log anomaly detection and natural language search, which help when you are stuck with messy logs you can't rewrite this quarter.

## Metrics: plenty of numbers, wrong ones

Three metric anti-patterns get their own rows. Unclear and misaligned SLIs and SLOs that don't match business or user expectations. Bad sampling intervals, which leave you either without data when you need it or drowning in it. And monitoring piles of metrics unrelated to customer experience, which he describes as a false sense of comfort. The AWS side: CloudWatch custom metrics and alarms built around SLIs and SLOs, configurable resolution, and AWS Compute Optimizer for steering towards the metrics that matter.

## Traces: the pillar nobody prioritises

Tracing has the longest list: traces not given priority, inconsistent trace IDs, code that isn't instrumented properly, over-instrumentation, long spans that cover a whole request lifecycle, and real user monitoring data never joined to APM data. AWS X-Ray carries most of these (consistent trace IDs across services, sampling rates, X-Ray SDKs), with OpenTelemetry as the option if you prefer it, and AWS Step Functions for breaking up long spans. His favourite detail is how cheap the first step is: with AWS Lambda, "enabling x ray is probably a one click."

## End to end: alert floods and blind spots

The big-picture anti-patterns are the ones on-call engineers recognise: alert overload and fatigue (CloudWatch Alarms with anomaly detection, Amazon SNS), disjointed tools with too many dashboards, ignored non-functional requirements (managed services such as Lambda and RDS), not understanding upstream and downstream dependencies (CloudFormation, Systems Manager), and environments that drift between prod, staging and test (Elastic Beanstalk, CodePipeline).

## Why is the missing plan the biggest one?

The closing section is the part worth the video. Teams jump straight into tooling. What he asks for instead is an observability maturity model with an end game: from reactive to proactive, to predictive, to autonomous, applied to logs, metrics and traces as well as infrastructure, networking and security. He is explicit that his model is not meant to be copied as is; build one that suits you, so that "observability is not just a destination, it's a journey," Indika Wimalasuriya said at Conf42 Observability 2024.

Progress gets measured in business terms: MTTD, MTTR, mean time between failures, availability, user experience, resource use, developer velocity and alignment with SLOs. If the business can't see the value, he warns, the business won't fund it.

## Who should watch

Teams on AWS who suspect they have the tools but not the results, and anyone who wants a checklist of observability anti-patterns to audit against. If you run multi-cloud or don't use AWS, the anti-pattern list still holds; the service mapping won't.

## Related Conf42 talks

- Indika Wimalasuriya's own deeper dive into an [observability maturity model](https://www.conf42.com/Cloud_Native_2024_Indika_Wimalasuriya_observability_maturity_model) at Conf42 Cloud Native 2024.
- Niladri Choudhuri on [SRE anti-patterns](https://www.conf42.com/Site_Reliability_Engineering_2022_Niladri_Choudhuri_sre_antipatterns) at Conf42 SRE 2022.
- Indika Wimalasuriya on [AWS observability with Datadog](https://www.conf42.com/Platform_Engineering_2024_Indika_Wimalasuriya_aws_observability_datadog) at Conf42 Platform Engineering 2024.

[Watch Indika Wimalasuriya's talk](https://www.conf42.com/Observability_2024_Indika_Wimalasuriya_ally_antipatterns_aws)

[Watch the talk on YouTube](https://youtu.be/Mn4eqXiZoHI).

## Watch the talk

[AWS: Your Ally Against Observability Anti-Patterns](https://www.conf42.com/Observability_2024_Indika_Wimalasuriya_ally_antipatterns_aws) at Conf42 Observability 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

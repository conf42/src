# Where did the account-opening event go? Observing event-driven apps on AWS

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/obs2024/where-did-the-account-opening-event-go

In short: Urmila Raju (AWS) at Conf42 Observability 2024 on observing event-driven apps on AWS - business SLAs first, then CloudWatch metrics, logs and X-Ray traces

A bank promises that a savings account opened in the mobile app will be live in two hours. A day later the customer calls: still nothing. The mobile team sees the request placed successfully; the core banking team never got it. At Conf42 Observability 2024, Urmila Raju, Senior Solutions Architect at AWS, uses that story to show how to make an event-driven application observable on AWS, starting from the business SLA and working down to CloudWatch metrics, logs and X-Ray traces.

It is an AWS-native talk, and it says so: the tools are CloudWatch, X-Ray and Lambda Powertools. The method, SLA first and telemetry second, carries over to any stack.

## Why is event-driven architecture hard to observe?

Urmila is a fan of EDA: loosely coupled teams ship independently, failures stay contained, async processing scales, and designing around business events brings business and technology people to the same table. But it is hard to get right, for three reasons: eventual consistency, end-to-end performance that suffers from one slow component, and business SLAs that span synchronous, near-real-time and batch steps.

Her opening question is the whole talk in one line: "So what happened to the account opening request? Or should I say, what happened to the account opening event?"

## Start with the SLAs, not the dashboards

The example workflow comes from event storming: the customer logs in, picks a product, eligibility gets checked, the request is placed, the account is opened, then interest schedules, push notifications, a welcome email and a survey follow, each from its own domain. The SLAs are explicit. Requests 24/7. Eligibility in real time, defined as 100 milliseconds. Account operational within two hours. Mobile notification within two hours. Welcome email within a day.

The architecture behind it uses API Gateway and Lambda for the synchronous eligibility check, EventBridge and SQS to carry the request to an on-premises core banking system, and EventBridge again to fan out the account-opened event. With serverless, the lower monitoring layers are AWS's job, so you can focus on application and business observability. The questions to answer: what if eligibility takes more than 100 ms, the account service is down, or the push notification fails?

## Which metrics catch a lost event?

Urmila walks up the AWS observability maturity model: foundational monitoring, intermediate insights, advanced correlation and anomaly detection, proactive root-cause identification. By her estimate, the built-in CloudWatch metrics cover about 70% of observability needs. The ones that matter here:

- **SQS** is pull-based, so `ApproximateAgeOfOldestMessage` rising means the consumer isn't keeping up. Alarm on it well before the two-hour SLA runs out.
- **EventBridge** is push-based, so the broker owns retries. Configure retries and a dead-letter queue based on the business SLA, then watch `DeadLetterQueueInvocations`: anything landing there is a failed event.
- **Lambda** invocations, duration, memory and concurrency, and **API Gateway** counts, latency, errors and throttling, which can be a deliberate defense rather than a problem.

Organize them with a namespace per application and dimensions per function, queue or event bus. For business metrics like sign-ups or revenue, emit custom metrics from the Lambda code, preferably through the Embedded Metric Format, which writes them asynchronously, instead of the synchronous PutMetric API that adds to execution time.

## Logs, insights and traces

Lambda Insights splits a function's time into cold start, bootstrap and execution, and finds memory leaks, costly functions and regressions after a new version; if eligibility alone runs longer than 100 ms, you know where the SLA went. API Gateway logs at ERROR or INFO level, and metric filters turn log patterns, such as a count of 403s, into metrics. CloudWatch Logs Insights queries find the 100 most expensive executions or the last 100 errors, and a natural-language query generator (in preview at the time) writes the query syntax for you.

For proactive work: threshold alarms routed to SNS or an incident tool, anomaly detection alarms that learn daily patterns (hundreds of account requests at midnight might be an attack, not a marketing win), and log pattern analysis that flags log shapes it has never seen. AWS X-Ray traces requests through API Gateway, Lambda and DynamoDB, and through EventBridge if the producer propagates the trace header, building a service map that shows where the 100 ms went. CloudWatch ServiceLens puts it all in one view.

## The eight-step checklist

Observe what matters to the business, measure against SLAs, identify telemetry sources, plan an alerting strategy with severities and actions, design dashboards for specific audiences, pick tools (OpenTelemetry, Prometheus and Grafana are valid choices on AWS too), make observability part of operational readiness, and iterate.

## Who should watch

Teams building serverless or event-driven systems on AWS, especially anyone who has lost an event between two queues. If you are not on AWS, the SLA-first method and the broker metrics still translate.

## Related Conf42 talks

- Vamsi Praveen Karanam on [AWS serverless workflows](https://www.conf42.com/Observability_2025_Vamsi_Praveen_Karanam_aws_serverless_workflows) at Conf42 Observability 2025.
- Anup Raja Sarabu on [asynchronous event-driven commerce](https://www.conf42.com/Observability_2025_Anup_Raja_Sarabu_asynchronous_eventdriven_commerce).
- Indika Wimalasuriya on [observability antipatterns on AWS](https://www.conf42.com/Observability_2024_Indika_Wimalasuriya_ally_antipatterns_aws) at the same event.

[Watch Urmila Raju's talk](https://www.conf42.com/Observability_2024_Urmila_Raju_modern_event_applications)

[Watch the talk on YouTube](https://youtu.be/LM4osBlokfk).

## Watch the talk

[Observability for Modern Event Driven Applications](https://www.conf42.com/Observability_2024_Urmila_Raju_modern_event_applications) at Conf42 Observability 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

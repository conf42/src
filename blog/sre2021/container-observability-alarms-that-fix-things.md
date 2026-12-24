# Container observability on AWS, down to the alarm that fixes itself

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/sre2021/container-observability-alarms-that-fix-things

In short: Suraj Muraleedharan (AWS) at Conf42 Site Reliability Engineering 2021 on logs, metrics, traces and SLOs for container workloads with CloudWatch and X-Ray

Observability is not a new set of signals, argues Suraj Muraleedharan, Senior DevOps Consultant at AWS. Logs, metrics and traces have always been there; observability is correlating them into one picture of the system. At Conf42 Site Reliability Engineering 2021 he applies that to container workloads on AWS: how to log so the logs are useful, how CloudWatch metrics, alarms and anomaly detection fit together, what X-Ray adds, and how to set SLOs without promising more nines than you can pay for. The most practical bit is an alarm that triggers a Lambda function to repair a broken security group.

It is a fundamentals talk mapped onto AWS-native tooling, with the SRE vocabulary at the end.

## What should good logging look like?

He splits logs into four categories, the same split the CNCF observability white paper uses: application logs, system logs (from the OS or AMI), audit logs (who did what, AWS CloudTrail being one example) and infrastructure logs (from Terraform, Chef or CloudFormation runs). Then the hygiene list:

- Change log levels per environment. In production, keep to errors; trace, debug and info belong in lower environments. Too much logging costs performance through file I/O.
- Never print sensitive information, and have a mechanism that checks for it.
- Use one consistent format via Log4j, Logback or your framework of choice, so the people analysing centralized logs can extract fields.
- In containers, write to stdout and let a DaemonSet aggregate, for example with Fluent Bit, into CloudWatch Logs or Elasticsearch.

## Metrics: alert now, plan later

Metrics serve two jobs in his framing: real-time monitoring and alerting (CPU past a 70% threshold, too many 404s or 500s) and trend analysis for right-sizing, such as starting a new app on two vCPUs and 4 GB of RAM and growing from the historical data. In CloudWatch, metrics are grouped by namespace and dimension, from defaults like API Gateway, Application Load Balancer, DynamoDB and EBS to custom ones like Container Insights and Prometheus.

Container Insights gives one view of an EKS or ECS cluster: CPU, memory, network, node count, disk and cluster failures. Performance events arrive in the embedded metric format, structured JSON that carries high-cardinality data. On plain EC2 the CloudWatch agent ships logs to the same place.

## Alarms that do more than page

He distinguishes metric alarms from composite alarms, which combine alarm states with a rule expression. Thresholds come with a choice: fire on the first breach, or only after the value stays over the line for several periods (his example uses three). Anomaly detection draws a band from statistical and machine learning models, two standard deviations wide in his example, and alerts when the metric leaves it.

What an alarm triggers is where it gets interesting. Beyond SNS email and Auto Scaling (scale out at 90% CPU, back in around 50%), he walks through automated remediation from an AWS blog post on incident management: a microservice behind an Application Load Balancer times out because traffic can't reach it, the alarm notifies an SNS topic, a Lambda function receives it, recognises the security group as the culprit and fixes the inbound or outbound rules. Or send the alert to Slack and do it ChatOps-style.

## Tracing with correlation IDs

X-Ray ties a chain of calls together through a trace ID in the X-Amzn-Trace-Id HTTP header, works with API Gateway and Application Load Balancer, and draws a service map where healthy services are green and failing ones red. His example, the Scorekeep sample app, breaks one request into DynamoDB session, update and put calls with timings for each.

## How many nines can you afford?

The SRE part is short and sensible. Don't track every metric; pick a few indicators that matter. Have as few SLOs as possible, agree them with every stakeholder, and spell out the conditions under which they hold. Define an error budget, which the slides set per quarter, as the objective measure of how unreliable a service may be.

Then the cost question. Suraj Muraleedharan said at Conf42 Site Reliability Engineering 2021: "the more available that you want to have your application, sometimes the cost associated with it is also high." Before you sign up for 99.9% or 99.95%, ask who owns disaster recovery, whether the run team has runbooks, how the build team hands over, and whether the team can ship fixes on its own. (One correction for note-takers: the talk puts 99.9% at about four and a half hours of downtime a year; the usual figure is closer to nine hours, while four and a half matches 99.95%.)

For hands-on practice he recommends the AWS observability workshop at observability.workshop.aws, a self-paced lab of about three to four hours.

## Who should watch

Teams running containers on EKS or ECS who have CloudWatch switched on but not much more. Engineers already deep in OpenTelemetry will find the AWS specifics more useful than the definitions.

## Related Conf42 talks

- Ozioma Uzoegwu on [observability for serverless applications](https://www.conf42.com/Site_Reliability_Engineering_2021_Ozioma_Uzoegwu_observability_serverless_application), from the same event.
- Josh Armitage on [lean product development with SLOs](https://www.conf42.com/Site_Reliability_Engineering_2021_Josh_Armitage_lean_product_development_SLOs), also at Conf42 Site Reliability Engineering 2021.
- Israel Heringer on [reliable monitoring and alerts](https://www.conf42.com/Cloud_Native_2024_Israel_Heringer_reliable_monitoring_alerts).

[Watch Suraj Muraleedharan's talk](https://www.conf42.com/Site_Reliability_Engineering_2021_Suraj_Muraleedharan_performance_container_workloads)

[Watch the talk on YouTube](https://youtu.be/m4DjN-VkeAY).

## Watch the talk

[Improve observability and operational performance for your container workloads](https://www.conf42.com/Site_Reliability_Engineering_2021_Suraj_Muraleedharan_performance_container_workloads) at Conf42 Site Reliability Engineering 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

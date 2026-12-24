# Observing a serverless app you can't SSH into

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/sre2021/serverless-observability-cloudwatch-xray-adot

In short: Ozioma Uzoegwu (AWS) at Conf42 Site Reliability Engineering 2021 on serverless observability with CloudWatch, X-Ray, ServiceLens and OpenTelemetry

Serverless hands most of the stack to the cloud provider, which also means there's no box to log into when a request goes missing between API Gateway and DynamoDB. At Conf42 Site Reliability Engineering 2021, Ozioma Uzoegwu, Solutions Architect at AWS, walks through how to observe a serverless application on AWS: built-in and custom metrics in Amazon CloudWatch, structured logs, tracing with AWS X-Ray, CloudWatch ServiceLens to tie them together, and the AWS Distro for OpenTelemetry for teams that don't want to be locked into one toolset.

It is an AWS services tour aimed at builders new to the topic, organised around a troubleshooting workflow that is worth stealing on any platform.

## What does observability mean for a pile of functions?

His serverless app is the classic one: static frontend on AWS Amplify Console, auth with Amazon Cognito, API Gateway in front of Lambda functions, data in DynamoDB, perhaps a Step Functions workflow (his example runs sentiment analysis on submitted feedback, stores it and notifies the owner via Amazon Chime). The developer's job is to understand latency, bottlenecks and failures between those services.

For the definition he borrows his colleague Nathan Peck's magic box: you inherit a box that turns a green circle into a pentagon ten milliseconds later, the people who built it have left, and there are no docs. One day it takes 2 seconds, another day it returns a blue hexagon, and then it catches fire. Ozioma Uzoegwu said at Conf42 Site Reliability Engineering 2021 that good observability "allows you to answer questions you did not know you need to ask."

## The troubleshooting workflow

The structure of the talk is the workflow itself: a question or an alarm, then a service map to find where to look, then traces, then trace analytics, then logs for the root cause. Each AWS service is slotted into a step.

## Metrics: built-in first, then your own

CloudWatch runs at a scale he quotes from AWS: more than 1 quadrillion metric observations, 3.9 trillion events and 100 PB of logs ingested each month. For serverless, the built-ins cover Lambda (invocations, errors, throttles, duration, concurrent executions), API Gateway (latency, 4xx and 5xx errors) and DynamoDB (consumed and available capacity units), with per-service and cross-service dashboards.

Built-ins don't cover business metrics such as revenue, daily sign-ups and page views, or operational ones such as time to recover or pages per incident. Those need custom metrics. You can call the PutMetricData API from the AWS SDK, which pushes synchronously and is charged per metric and per call, or use the CloudWatch embedded metric format: write structured JSON logs that carry the metrics, and CloudWatch extracts them for you. Client libraries exist for Node, Python and Java.

## Logs and alarms

API Gateway logs at error or info level, set per stage or overridden per method. Lambda logs go through your language's console logging or the embedded metric format, and can be exported to Amazon OpenSearch Service or S3. CloudWatch Logs Insights then queries up to 20 log groups at once; his examples list the 100 most expensive invocations by billed duration and chart average, max, min and p90 duration in five-minute windows. Alarms come with static thresholds or CloudWatch anomaly detection, which learns a metric's pattern and alerts when it breaks.

## Traces and the single pane

X-Ray is a checkbox (or an infrastructure-as-code setting) on Lambda; API Gateway adds the tracing header to HTTP calls. A trace shows each hop with its latency, and X-Ray analytics compares trace sets across time ranges or by attributes such as status code or a custom username. ServiceLens joins metrics, logs and traces in one place. In the demo he filters traces down to Firefox users on Windows, picks the p95 to p99 slice, and follows one request from API Gateway through Lambda to DynamoDB, logs included.

## Why OpenTelemetry?

He cites a survey: 50% of companies use at least five observability tools, and within that group, 30% use more than ten. Each means another SDK or agent, more compute, and manual correlation between tools. OpenTelemetry standardises how you instrument, collect and export metrics, logs and traces. AWS Distro for OpenTelemetry is AWS's upstream-first, supported distribution, shipped as a Lambda layer so you don't touch function code, exporting to CloudWatch, X-Ray, Amazon Managed Service for Prometheus, OpenSearch or partner tools. Amazon Managed Grafana handles the dashboards.

For further reading he points to Lambda Powertools and the AWS Lambda Operator Guide.

## Who should watch

Developers starting their first production serverless app on AWS, and SREs inheriting one. If you already live in X-Ray, the OpenTelemetry section is the part to skip to.

## Related Conf42 talks

- Suraj Muraleedharan on [observability for container workloads](https://www.conf42.com/Site_Reliability_Engineering_2021_Suraj_Muraleedharan_performance_container_workloads), from the same event.
- Aviad Mor on [observability for serverless, asynchronous and managed services](https://www.conf42.com/Cloud_Native_2021_Aviad_Mor_observability_serverless_asynchronous_managed_services).
- Gunnar Grosch on [chaos for serverless with AWS Fault Injection Simulator](https://www.conf42.com/Chaos_Engineering_2022_Gunnar_Grosch_serverless_aws_fault_injection_simulator).

[Watch Ozioma Uzoegwu's talk](https://www.conf42.com/Site_Reliability_Engineering_2021_Ozioma_Uzoegwu_observability_serverless_application)

[Watch the talk on YouTube](https://youtu.be/PVCsOPzpJgY).

## Watch the talk

[Observability in Serverless Application](https://www.conf42.com/Site_Reliability_Engineering_2021_Ozioma_Uzoegwu_observability_serverless_application) at Conf42 Site Reliability Engineering 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

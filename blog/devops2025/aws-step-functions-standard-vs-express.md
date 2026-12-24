# AWS Step Functions done right starts with standard vs express

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/devops2025/aws-step-functions-standard-vs-express

In short: Bharat Vishal Tiwary of Amazon at Conf42 DevOps 2025 on orchestration vs choreography and Step Functions practices for timeouts, retries, payloads and cost.

A state machine that waits forever doesn't fail, it just never finishes, and nobody gets paged. At Conf42 DevOps 2025, Bharat Vishal Tiwary, a software development engineer at Amazon, walked through serverless workflow orchestration with AWS Step Functions, and the best practices section, from timeouts to payload size, is where the talk earns its slot.

The first half is introductory: what serverless is, what a workflow is (making coffee, in his example), and how microservices talk to each other. If you've shipped Step Functions before, skip ahead to the second half.

## Orchestration or choreography

Bharat frames the choice with an order flow: when a customer places an order, something has to notify them, prepare the order and record metrics. In orchestration, a central service calls each of those in turn, like a conductor in front of an orchestra. In choreography, each service reacts independently to events from a broker. Orchestration gives explicit control, simpler workflow definitions and centralised error handling, at the cost of flexibility. Choreography gives service autonomy but needs distributed error handling and more complex monitoring. When you need a clear view of what happened and when, orchestration wins, which is the case the talk is about.

He also lists the field: Apache Airflow, Google Workflows, Microsoft Power Automate, Dagster and Argo, alongside Step Functions.

## The building blocks

A Step Functions workflow is a state machine built from a handful of components: request-response calls, choice states for branching, retries with backoff, human-in-the-loop approvals, parallel branches and map states for dynamic fan-out. You can drag them together in Workflow Studio in the console, or write Amazon States Language, a JSON-like definition, for version control. AWS CDK can lint the infrastructure code and generate validated CloudFormation templates before deployment.

## Pick the workflow type first

The most important design decision comes first. Standard workflows run up to a year, guarantee exactly-once execution, are billed per state transition and suit long-running or non-idempotent work, like an approval that might take three days or a payment you must never run twice. Express workflows are capped at five minutes, give at-least-once semantics for async and at-most-once for sync, cost far less, and handle high-volume, idempotent work. You can also combine them: a standard parent can invoke express children synchronously, though not the reverse.

## Timeouts, retries and the 15-minute rule

The practical list is worth a screenshot:

- Amazon States Language has no default timeout on a state, so a task can wait indefinitely without failing. Set timeouts, and use heartbeats on callback tasks that use a task token.
- Split exceptions into retriable (a dependency exception from SQS) and non-retriable (a null pointer), and retry only the first kind.
- Lambda for parallel, short tasks; Fargate for anything over 15 minutes; ECS or EKS when you need container control.
- Make every Lambda idempotent, don't hard-code Lambda function names (CloudFormation may prefix them), and version both functions and state machine definitions.
- For DynamoDB, use optimistic locking, transactions or conditional writes to avoid race conditions.
- Pass large payloads as S3 ARNs instead of inline.
- Watch the event history quota; start a new execution before you hit it.

For operations, the CloudWatch metrics to watch are state transitions, throttled transitions, execution duration, throttled execution starts and task failures. Add IAM roles per task, encryption at rest and in transit, CloudTrail and resource-level permissions. For cost, choose the workflow type deliberately and tag resources.

## Who should watch

Backend and platform engineers about to build their first non-trivial state machine on AWS, and reviewers who want a checklist for a Step Functions design review.

## Related Conf42 talks

- Oskar Neumann's [One Step Ahead: Modern Application Architecture with AWS Step Functions](https://www.conf42.com/Cloud_Native_2023_Oskar_Neumann_modern_application_architecture_aws_step_functions) goes deeper on architecture.
- Md Mostafa Al Mahmud's [Event-Driven Architectures: Orchestrating Cloud Native Workflows](https://www.conf42.com/Cloud_Native_2024_Md_Mostafa_Al_Mahmud_eventdriven_architectures_orchestrating) takes the choreography side.
- Mohammed Fazalullah's [Build and orchestrate serverless generative AI applications](https://www.conf42.com/Cloud_Native_2024_Mohammed_Fazalullah_build_orchestrate_serverless) applies orchestration to GenAI.

[Watch Bharat Vishal Tiwary's talk](https://www.conf42.com/DevOps_2025_Bharat_Vishal_Tiwary_aws_serverless_workflow)

[Watch the talk on YouTube](https://youtu.be/0hCOhzauffo).

## Watch the talk

[Serverless Workflow Orchestration on AWS](https://www.conf42.com/DevOps_2025_Bharat_Vishal_Tiwary_aws_serverless_workflow) at Conf42 DevOps 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

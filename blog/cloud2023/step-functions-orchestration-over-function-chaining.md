# Stop chaining Lambdas by hand and let a state machine hold the state

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/cloud2023/step-functions-orchestration-over-function-chaining

In short: Oskar Neumann (AWS) at Conf42 Cloud Native 2023 on AWS Step Functions as the orchestrator that replaces chained Lambdas, queues and DB bookkeeping

Every serverless app starts as one Lambda function and ends as forty, talking to each other through queues, a DynamoDB table and a prayer. At Conf42 Cloud Native 2023, Oskar Neumann, Solutions Architect at AWS, walked through AWS Step Functions as the place to put that coordination: a state machine that owns sequencing, retries, branching and error handling, so your functions can go back to doing one thing each.

It is an AWS talk about an AWS service, and a well-organised tour of it: the why, the Amazon States Language, data flow between states, workflow types and the tooling.

## Why not just call the next function?

Neumann opens with the familiar wish list: sequence task A before B, retry what fails, catch errors, run things in parallel, choose a branch based on a result. Then he walks through the four ways people usually get there without an orchestrator, and what each costs.

- **Method calls** glue functions together, but you lose small independent functions that do one thing well.
- **Function chaining** synchronously doesn't scale; asynchronously, error handling gets hard and finding out about failures needs extra plumbing.
- **Coordination through a database** (DynamoDB or a relational one, SQL transactions) works and people get good results, but it is a lot of work.
- **Coordination through queues or streams** means bookkeeping: catch the failure, write the state back to the queue, and build timeouts and retries yourself.

His conclusion: "Business workflows are rarely sequential from start to finish", Oskar Neumann said at Conf42 Cloud Native 2023, so isolate tasks into logical components and centralise orchestration in a workflow.

## What a Step Functions workflow is made of

A workflow is a state machine of states joined by transitions, written in the Amazon States Language (ASL), which he describes as assembly for the workflow. You can drag and drop it in Workflow Studio, write the JSON, or generate it with the CDK or the Data Science SDK for Python.

The running example is an image pipeline: extract metadata with a Lambda function, check the image type (fail if unsupported), store the metadata, then in parallel run recognition and generate a thumbnail, and finally add the recognised tags. The eight state types do the rest: Task, Choice, Wait, Parallel, Map, Pass, Succeed and Fail.

Integrations come in two flavours. Optimized integrations (17 services per the slides) get extra Workflow Studio support but no performance benefit; SDK integrations reach over 200 AWS services and over 10,000 API actions directly, so you write fewer Lambda functions whose only job is calling an API. On top of that sit three patterns: request-response, run a job and wait (`.sync`), and wait for a callback with a task token.

## The JSONPath plumbing is where people get lost

The most practically useful section is the anatomy of a state. Input flows through `InputPath` (select part of the input), `Parameters` (build the key-value pairs passed to the integration), the integration itself, `ResultSelector` (reshape the task result), `ResultPath` (merge the result back into the input, or overwrite it) and `OutputPath` (filter the final output). Each uses JSONPath starting with `$`. The context object (`$$.Execution.Id`, start time and more) and intrinsic functions such as `States.Format` and `States.StringToJson` let you massage data without a Lambda in between.

If you have ever lost an afternoon because `ResultPath` silently replaced your whole input, this part is for you.

## Standard or Express?

The slides spell out the trade-off. Standard workflows run up to 365 days at over 2,000 execution starts per second, with executions kept for 90 days and visual debugging; good for IT automation, order processing, billing, ML training. Express workflows cap at 5 minutes but start over 100,000 executions per second, with logs only in CloudWatch; good for event-driven microservices, IoT ingestion and high-volume processing.

## Patterns and best practices

Catch and Retry blocks (with interval, max attempts and backoff rate), nested child workflows for building big flows out of small ones, and tooling: Workflow Studio, the AWS Toolkit for Visual Studio Code, SAM or CDK, and Step Functions Local as a JAR or Docker image with mocked service integrations. His closing list is short and worth pinning: pick the right workflow type, set timeouts so executions don't get stuck, pass large payloads through S3, watch the history quota, and handle Lambda service exceptions such as throttling.

## Who should watch

Developers whose serverless app has outgrown one Lambda calling the next, and architects deciding between Step Functions and hand-rolled queue choreography. Seasoned Step Functions users will mostly be reviewing.

## Related Conf42 talks

- Mohammed Fazalullah on [building and orchestrating serverless apps](https://www.conf42.com/Cloud_Native_2024_Mohammed_Fazalullah_build_orchestrate_serverless) at Conf42 Cloud Native 2024.
- Md Mostafa Al Mahmud on [orchestrating event-driven architectures](https://www.conf42.com/Cloud_Native_2024_Md_Mostafa_Al_Mahmud_eventdriven_architectures_orchestrating).
- Bharat Vishal Tiwary on [AWS serverless workflows](https://www.conf42.com/DevOps_2025_Bharat_Vishal_Tiwary_aws_serverless_workflow).

[Watch Oskar Neumann's talk](https://www.conf42.com/Cloud_Native_2023_Oskar_Neumann_modern_application_architecture_aws_step_functions)

[Watch the talk on YouTube](https://youtu.be/foZn6hY2zCY).

## Watch the talk

[One Step Ahead: Modern Application Architecture with AWS Step Functions](https://www.conf42.com/Cloud_Native_2023_Oskar_Neumann_modern_application_architecture_aws_step_functions) at Conf42 Cloud Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

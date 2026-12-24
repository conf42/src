# AWS SAM across the whole serverless lifecycle, not just templates

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/cloud2025/aws-sam-serverless-genai-app-walkthrough

In short: Urmila Raju of AWS at Conf42 Cloud Native 2025 builds an event-driven GenAI app with AWS SAM, from sam init and local invokes to sam sync and pipelines.

Infrastructure as code for serverless is awkward because the business logic lives inside the infrastructure: EventBridge rules, Step Functions workflows, Lambda runtimes. At Conf42 Cloud Native 2025, [Urmila Raju](https://www.conf42.com/Cloud_Native_2025_Urmila_Raju_deployment_automation_scalability), Senior Solutions Architect at AWS, showed how AWS SAM (the Serverless Application Model) covers that whole cycle, using a GenAI app that summarises Conf42 Cloud Native 2025 sessions as the running example.

It's an AWS talk about an AWS tool, and a long, hands-on one. Expect a terminal on screen for most of it.

## Start with your operating model, then pick the tool

Raju doesn't open with SAM. She opens with how your organisation runs the cloud: traditional ops with separate app and platform teams, then distributed and decentralised DevOps, which differ in how much autonomy application teams get versus how much control the platform team keeps. The tool should follow that. She lays out the options fairly: CloudFormation in YAML, SAM on top of it, the CDK if your teams want to write infrastructure in Python, and Terraform or the Serverless Framework if you need something platform-agnostic. Her one caveat on the open source tools is timing: new AWS features land in CloudFormation first, so SAM picks them up immediately, while third-party tools take a while to catch up.

## The demo app is a small event-driven system

The app asks an attendee for their name and a session, fetches that session's abstract from a DynamoDB table, and asks a model on Amazon Bedrock (an Anthropic Claude 3 model, in the Step Functions execution she opens) for a summary. Then it takes a rating and free-text feedback and writes a thank-you note that reflects the sentiment. She rates her own session as excellent, which is the most relatable moment in any demo.

Under the hood, API Gateway calls a Lambda that only publishes an event to EventBridge; responses go back to the front end asynchronously. EventBridge rules route each event type to a Step Functions state machine, and the architecture splits cleanly across teams: integration, business logic, GenAI, front end. She builds only the integration team's slice live.

## What SAM actually saves you

A SAM template is CloudFormation with a `Transform` line; at build time it expands into a full CloudFormation stack. The serverless shorthand (`AWS::Serverless::Function` and friends, nine resource types in all) lets a few lines create a Lambda, an API Gateway, a DynamoDB table and the IAM role between them. She points to 75+ ready-made policy templates that scope a function to, say, read-only access on one table, and 19+ event source types that can trigger a function.

## The CLI is the bigger half

The rest of the talk walks the SAM CLI through the development cycle:

- `sam init` scaffolds a project from a quick-start template.
- `sam local generate-event` produces sample payloads for a source like API Gateway, and `sam local invoke -e` runs the function in a local Lambda container, which is why Docker is a prerequisite.
- For a REST API with real response mappings, she exports an existing API as OpenAPI YAML and points the template's definition at it, then runs `sam validate` and `sam deploy --guided`.
- `sam sync` pushes code changes without a full stack deployment, which pairs well with Step Functions: design the workflow in the console's studio, paste the ASL JSON into the project, and sync.
- `sam pipeline init --bootstrap` creates the buckets and roles for a multi-stage pipeline on one of five supported CI/CD systems, giving a platform team control over who deploys what, where.

## Who should watch

Teams already on AWS Lambda who have only used SAM as a template format, and platform engineers deciding how much deployment freedom app teams should get. If you're committed to Terraform across clouds, the operating-model section is still worth the first ten minutes.

## Related Conf42 talks

- [One Step Ahead: Modern Application Architecture with AWS Step Functions](https://www.conf42.com/Cloud_Native_2023_Oskar_Neumann_modern_application_architecture_aws_step_functions) by Oskar Neumann at Conf42 Cloud Native 2023.
- [So You Want To Build An Event Driven System?](https://www.conf42.com/Cloud_Native_2024_James_Eastham_event_driven_system) by James Eastham at Conf42 Cloud Native 2024.
- [How I built a serverless first SaaS startup in 30 days](https://www.conf42.com/Cloud_Native_2023_Sam_Williams_serverless_first_saas_startup_in_30_days) by Sam Williams at Conf42 Cloud Native 2023.

[Watch Urmila Raju's talk](https://www.conf42.com/Cloud_Native_2025_Urmila_Raju_deployment_automation_scalability) or the [YouTube recording](https://youtu.be/7OejCRpNfI0).

## Watch the talk

[Streamline your Cloud Native Application Deployment using AWS SAM](https://www.conf42.com/Cloud_Native_2025_Urmila_Raju_deployment_automation_scalability) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

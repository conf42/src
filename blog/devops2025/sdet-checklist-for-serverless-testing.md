# An SDET's checklist for testing cloud and serverless systems

Conf42 Blog, 2026-12-07. https://www.conf42.com/blog/devops2025/sdet-checklist-for-serverless-testing

In short: Saili Maliye at Conf42 DevOps 2025 maps what SDETs should automate in the cloud, from IaC checks, API contracts and cold starts to fault injection and cleanup.

Testing a serverless app means testing the infrastructure too, because half of what can break lives in a Terraform file rather than in your code. At Conf42 DevOps 2025, Saili Maliye, a Tools and Automation Engineer with close to ten years as an SDET, laid out the areas a test engineer has to own in cloud and serverless environments, with the tools for each and the traps she has seen along the way.

It is a broad survey rather than a single war story: eight areas, each with a why, a toolbox and a short how-to. Think of it as a checklist you can hold your current test strategy against.

## Test the infrastructure before it exists

Saili starts with infrastructure as code, because misconfigured templates turn into security holes, surprise bills and bottlenecks. Her advice: validate Terraform, CloudFormation or Azure Resource Manager templates before deploying, using a tool like Terratest; lint them against security and performance standards with a tool like Checkov; wire up automated rollbacks; and check regularly for drift between what the code says and what is running.

## APIs are the backbone, so test them in layers

In a serverless system the API is where services meet, and a bug there ripples. Saili's layering is sensible: functional tests for status codes and payloads first, then integration tests across APIs, contract tests to pin down dependencies between services, fault injection for error handling, security tests for authentication, authorisation and input sanitisation, and schema validation against an OpenAPI spec. Rest Assured, Postman, Newman and Karate all get a mention; the talk's demos lean on Java.

## Cold starts are a performance bug you can test for

Serverless brings its own performance quirks: cold starts, concurrency limits and scaling behaviour under spikes. Saili suggests generating traffic specifically to expose cold-start and concurrency effects, watching latency and throughput under different loads, and running distributed load tests with Gatling, JMeter or Artillery, with AWS X-Ray to see where the time goes. Then put it in the CI/CD pipeline so it runs every time, not once before launch. For the cold starts themselves, her fixes are warm-up scripts and caching on the critical paths.

## Break it on purpose, then clean up after yourself

Two sections stand out because they are the easiest to postpone. Fault injection with Chaos Monkey, Gremlin, AWS Fault Injection Simulator or LitmusChaos lets you rehearse latency, timeouts and dead dependencies, including cascading failures between microservices, before a user does it for you.

The other is environment cleanup, which Saili calls often overlooked. Test runs leave resources behind, and in the cloud forgotten resources bill by the hour. Her fixes: scripts that find and remove unused resources, lifecycle policies for old snapshots and objects, cleanup jobs scheduled after deployments and test runs, and tagging so you know what belongs to whom. Every team has a mystery load balancer; this is how you stop growing more.

## Start small, keep tests modular

The closing advice is practical. Automate one area first, such as API tests, then expand. Fail fast by testing early. Keep tests small, reusable and independent so debugging stays cheap. Treat security as part of the automation rather than a separate phase, watch the cost of running tests in the cloud, and resist tool sprawl: pick a set of tools that work together and document the workflow. For growth, she recommends cloud certifications, getting hands-on with Lambda, Azure Functions or Google Cloud Functions, mastering one language, and sitting closer to the DevOps team.

## Who should watch

SDETs and QA engineers moving from web or mobile testing into cloud-native work, and leads who want a map of what "testing the platform" should cover. It is an overview; if you already run contract tests and chaos experiments in CI, you will mostly be ticking boxes.

## Related Conf42 talks

- [Barkatul Mujauddin on API testing](https://www.conf42.com/Cloud_Native_2023_Barkatul_Mujauddin_api_testing) at Conf42 Cloud Native 2023.
- [Gunnar Grosch on chaos engineering for serverless with AWS Fault Injection Simulator](https://www.conf42.com/Chaos_Engineering_2022_Gunnar_Grosch_serverless_aws_fault_injection_simulator).
- [Efi Merdler-Kravitz on CI/CD for serverless](https://www.conf42.com/Cloud_Native_2021_Efi_MerdlerKravitz_cicd_serverless).

[Watch Saili Maliye's talk](https://www.conf42.com/DevOps_2025_Saili_Maliye_serverless_automation_success)

[Watch the talk on YouTube](https://youtu.be/_gxUgFhRtR8).

## Watch the talk

[Mastering Cloud and Serverless Automation: The SDET’s Guide to Success](https://www.conf42.com/DevOps_2025_Saili_Maliye_serverless_automation_success) at Conf42 DevOps 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

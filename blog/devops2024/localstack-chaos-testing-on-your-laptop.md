# Break AWS on your laptop before AWS breaks it for you

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/devops2024/localstack-chaos-testing-on-your-laptop

In short: Harsh Mishra (LocalStack) at Conf42 DevOps 2024 on shifting cloud chaos testing left with LocalStack and fault injection running locally

Chaos testing cloud components usually means doing it in staging or production, because the managed services are proprietary and there is nowhere else to run them. At Conf42 DevOps 2024, Harsh Mishra, Software Engineer at LocalStack, shows the alternative: run an AWS emulator in a Docker container on your laptop, point the AWS Fault Injection Simulator (FIS) at it, and watch a whole region go dark without paying for a single real resource.

This is a vendor engineer demoing his company's open source emulator, and he says so up front. The method, though, applies to whatever emulation layer you use.

## Why not just chaos test in the cloud?

Mishra's argument is about the gaps unit and integration tests leave: missing error handlers, missing health checks, missing fallbacks, the failures that come from your provider rather than your code. Testing those on real cloud has two costs. Deploying the full set of databases, message queues, Kafka and Kubernetes clusters costs real money, and some of these experiments take hours, days or weeks to run reliably, which kills the agility DevOps is meant to buy.

He name-checks the established tools (Chaos Monkey, LitmusChaos with its Chaos Center, Chaos Mesh, ChaosBlade, Chaos Toolkit) and points viewers to Pablo Chacin's earlier Conf42 Chaos Engineering keynote on shifting chaos testing left with Grafana k6.

## Mocks, service emulators, cloud emulators

The most useful part of the talk is the testability pyramid for cloud code. At the top, mock libraries such as Moto, which redirects AWS API calls from your tests to fake resources via decorators. Below them, single-service emulators such as DynamoDB Local. Then full cloud emulation, where many services run locally and talk to each other. At the bottom, real staging.

His DynamoDB example draws the line neatly. A mock returns a parsable API response with random attributes and no state; an emulator actually stores and retrieves what you wrote. Single-service emulators still fall short: you cannot hook DynamoDB Local up to AppSync or Lambda, and they lag behind the real APIs. Mocks are fine for scoping a unit test, but a chaos suite built on them diverges from production behaviour, which defeats the point.

## An RDS failover in under two minutes

The first demo is a Python script using boto3 that creates a global RDS cluster with primary and secondary clusters across regions, triggers a global cluster failover and asserts that the standby was promoted. LocalStack installs via pip, starts with one command, and listens on localhost port 4566; the SDK just gets a different endpoint URL. On real AWS, Mishra says, setting this up takes more than an hour. Locally the assertions pass in a minute or two, and stopping the container removes everything, ephemeral by design.

## Taking Lambda and a region offline

The second demo is a serverless image resizer: Lambda functions, an S3-hosted website, SSM parameters and SNS topics, deployed locally with one script. Upload a photo, get a resized copy. Then he opens a chaos dashboard with predefined FIS experiment templates and makes Lambda unavailable. The next upload produces no resized image, and the container logs show the Lambda invocation failing per the FIS configuration. Next experiment: take all of us-east-1 down to simulate a regional outage, and the S3-served site itself starts throwing exceptions. Stop the experiment, refresh, and the app is back.

He notes FIS locally can also add latency to every API call and inject faults into DynamoDB or Kinesis, which is where most real-world surprises live.

## How should you structure the suite?

The closing advice is classic chaos engineering method, applied to a laptop. Establish a steady state first, measured by throughput, error rate or latency. Write a hypothesis that matches real-world events. Sort experiments into knowns and unknowns, start with the knowns because they are the low-hanging fruit, then go looking for the unknowns. Then put the experiments in CI so every infrastructure change is checked against them. In his words, cloud emulators "can always help you around with some of the low impact risks, like a missing failover, a missing handler, or things that might just fall under your radar during your usual unit testing or integration testing setup."

## Who should watch

Developers building on AWS who have never chaos tested because staging is too expensive or too shared to break on purpose. Seasoned chaos engineers will find the method familiar; the value is in seeing FIS experiments run against emulated services in seconds.

## Related Conf42 talks

- Pablo Chacin on [shifting left chaos testing](https://www.conf42.com/Chaos_Engineering_2023_Pablo_Chacin_shifting_left_chaos_testing) at Conf42 Chaos Engineering 2023.
- Gunnar Grosch on [chaos for serverless with AWS Fault Injection Simulator](https://www.conf42.com/Chaos_Engineering_2022_Gunnar_Grosch_serverless_aws_fault_injection_simulator) at Conf42 Chaos Engineering 2022.
- Samuel Baruffi on [AWS FIS in practice](https://www.conf42.com/Chaos_Engineering_2023_Samuel_Baruffi_cloud_aws_fault_injection_simulator_fis) at Conf42 Chaos Engineering 2023.

[Watch Harsh Mishra's talk](https://www.conf42.com/DevOps_2024_Harsh_Mishra_shift_left_chaos_testing)

[Watch the talk on YouTube](https://youtu.be/A5QrrqWa1uQ).

## Watch the talk

[Shift Left Cloud Chaos Testing on Your Local Machine!](https://www.conf42.com/DevOps_2024_Harsh_Mishra_shift_left_chaos_testing) at Conf42 DevOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

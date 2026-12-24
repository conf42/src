# AWS FIS terminates real instances, so bring stop conditions

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/ce2023/aws-fis-kills-real-instances

In short: Samuel Baruffi (AWS) at Conf42 Chaos Engineering 2023 on AWS Fault Injection Simulator templates, targets, stop conditions and a live instance kill

An auto scaling group with two instances sounds redundant until one of them dies during a traffic spike. Samuel Baruffi, Senior Solutions Architect at AWS, used his Conf42 Chaos Engineering 2023 talk to walk through AWS Fault Injection Simulator (FIS), the managed chaos service, and then killed one of his own two nginx instances live to show that redundant and fine are different things.

It is a vendor talk about an AWS service, given by AWS, and it is a clear one: the building blocks, the safety rails and a demo that does not go perfectly, which is the point.

## Why do teams struggle to run chaos on their own?

Baruffi opens with how many steps hide inside one client-to-server message: the network delivers, the server validates, updates state, replies, the client validates and updates its own state. Every step can fail, and then you multiply by thousands of microservices. Traditional tests verify known conditions; they do not tell you what happens when a disk fills because log rotation was never set up.

AWS, he says, collected four complaints from customers who tried chaos engineering on their own: stitching together tools and homemade scripts, needing lots of agents and libraries to start, ensuring safety, and reproducing real-world events that are rarely a single failure but several, in sequence or in parallel.

## What are the building blocks?

FIS has four components, defined in JSON or YAML so they can be version-controlled and code-reviewed:

- **Actions**: the fault to inject, namespaced as `aws:<service>:<action>`, with parameters such as duration or the share of requests to throttle. Actions can run in parallel or in sequence (a wait action can follow a stop-instances action). Some host-level actions on EC2 go through the Systems Manager agent.
- **Targets**: which resources get hit, by resource IDs, tags and filters, with a selection mode - all, a count, a percentage or random. His example picks exactly two running EC2 instances in us-east-1a tagged environment=test, in one VPC.
- **Experiment templates**: actions plus targets, an IAM role, and the stop-condition alarms.
- **Experiments**: a snapshot of a template each time it runs, with who started it, status and results.

The supported faults at the time included EC2 API errors and throttling, latency injection, killing ECS containers, terminating EKS nodes, and the newer network disruption and EBS I/O pause actions.

## Real faults need real guardrails

The detail that matters most: faults are injected at the service control plane level. Terminate an instance in an experiment and AWS terminates the instance. There is no metric trickery, so a sloppy target filter is an outage you scheduled yourself.

The safeguards are CloudWatch (or third-party) alarms wired up as stop conditions, with EventBridge telling FIS to halt and roll back. IAM decides who can start experiments, and tag policies can restrict which resources are fair game - only instances tagged as test, say. "I highly recommend every single time you create a stop condition," Baruffi said at Conf42 Chaos Engineering 2023, while skipping one for the demo. The console asked him twice whether he was sure.

## From one-off experiments to CI/CD

His adoption path runs from one-off experiments (verify a new service, expose monitoring blind spots) to game days that rehearse a promotion day or a launch, then to automation: experiments on a recurring schedule, experiments triggered by events like an auto scaling action, and a stage in the CI/CD pipeline that runs experiments against every staging deploy. The more automated it gets, the more the stop conditions earn their keep, because nobody is watching the button.

## What did the demo show?

Two EC2 instances running nginx behind a load balancer, in two availability zones, with an auto scaling group at desired and minimum capacity two. Hypothesis: lose one instance under load and the application stays up. The template targets instances by tag, filters on running state and selects 50%.

Under synthetic load from Lambda functions, FIS terminated one instance. The application stayed up, and the auto scaling group started a replacement, but the dashboard told the real story: more than half the requests returning HTTP 500s or failing to connect, CPU on the survivor above 60%, and response times up to a 2.6-second maximum and a 1.3-second average. His fix as the owner: more instances across three or four availability zones. Hypothesis disproved, which is the useful outcome.

## Who should watch

Teams on AWS that want managed chaos rather than a folder of scripts, and anyone who wants a clear mental model of templates, targets and stop conditions before touching the console. Non-AWS shops will get less from it.

## Related Conf42 talks

- Gunnar Grosch on [serverless chaos with AWS Fault Injection Simulator](https://www.conf42.com/Chaos_Engineering_2022_Gunnar_Grosch_serverless_aws_fault_injection_simulator) at Conf42 Chaos Engineering 2022.
- Mandi Walls on [game days and chaos engineering](https://www.conf42.com/Incident_Management_2022_Mandi_Walls_game_days_chaos_engineering) at Conf42 Incident Management 2022.
- Pablo Chacin on [shifting chaos testing left with k6](https://www.conf42.com/Chaos_Engineering_2023_Pablo_Chacin_shifting_left_chaos_testing) at the same event.

[Watch Samuel Baruffi's talk](https://www.conf42.com/Chaos_Engineering_2023_Samuel_Baruffi_cloud_aws_fault_injection_simulator_fis)

[Watch the talk on YouTube](https://youtu.be/R23q51wkvY4).

## Watch the talk

[Cloud Chaos Engineering with AWS Fault Injection Simulator (FIS)](https://www.conf42.com/Chaos_Engineering_2023_Samuel_Baruffi_cloud_aws_fault_injection_simulator_fis) at Conf42 Chaos Engineering 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

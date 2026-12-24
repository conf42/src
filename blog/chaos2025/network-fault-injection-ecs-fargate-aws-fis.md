# Injecting network faults into ECS on Fargate with AWS FIS

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/chaos2025/network-fault-injection-ecs-fargate-aws-fis

In short: Sunil Govindankutty of AWS at Conf42 Chaos Engineering 2025 demos latency, black hole and packet loss experiments on an ECS Fargate API with AWS FIS.

The most useful chaos experiment is the one that proves your hypothesis wrong. At Conf42 Chaos Engineering 2025, [Sunil Govindankutty](https://www.conf42.com/Chaos_Engineering_2025_Sunil_Govindankutty_network_resilience_experiments), Enterprise Support Lead at AWS and a member of its resilience technical community, ran network fault experiments against a containerised API on Amazon ECS with AWS Fargate using AWS Fault Injection Service (FIS), and the black hole experiment did exactly that: instead of a friendly error, the API returned 500s and the load generator timed out.

It's an AWS engineer demoing AWS tooling, and a very clean one, because the demo follows the chaos engineering method step by step.

## ECS, Fargate and the faults that matter

He opens with Werner Vogels' line that everything fails all the time, then a quick primer: ECS schedules, heals and scales containers; Fargate runs each task in its own kernel without servers to manage; tasks come from task definitions, services keep them running and registered with load balancers, clusters group them.

Then the three network faults FIS can now inject into Fargate tasks:

- **Latency**, the kind you get from congestion, route changes or slow DNS.
- **Black hole**, where packets are silently dropped, TCP connections hang and dependencies return nothing at all.
- **Packet loss**, partial drops that show up as odd patterns in monitoring.

FIS packages actions, targets and safeguards into an experiment template, and the safeguards matter: attach a CloudWatch alarm as a stop condition and FIS halts the experiment when it fires, keeping the blast radius small. It integrates with EventBridge for third-party monitoring, and the experiment report can double as testing evidence for compliance teams.

## Prerequisites before any fault

The demo app is a CRUD API on an ECS Fargate cluster backed by an RDS MySQL database, with each task running the app container alongside an SSM agent container (a prerequisite for network faults on Fargate). Before injecting anything, he puts the prerequisites in place: a CloudWatch dashboard (no monitoring means the tree-falls-in-the-forest problem), synthetic load from an Artillery script since lower environments lack real traffic, and a check that there are no existing errors, since known errors should be fixed before experimenting.

Then the steady state: API Gateway latency around 22 to 25 ms from the system's view, and end-user P90 around 75 to 150 ms.

## Experiment one: latency, as predicted

The hypothesis: adding 200 ms of latency between the compute layer and the database will raise overall latency, but it will stay within the healthy threshold. The template targets the ECS tasks by cluster and service name, runs for five minutes, and the dashboard shows end-user P90 climbing to about 262 ms. Whether that's acceptable, Govindankutty notes, is a decision for you and your stakeholders. If not, the remedy might be failing the database over to a standby. Metrics returned to normal after the experiment, which is its own small confidence boost.

## Experiment two: black hole, not as predicted

The second hypothesis was that if TCP traffic to the RDS port is black-holed, the app will detect it and return a user-friendly error. Instead, API Gateway threw 500 errors and Artillery saw timeouts. Back to the drawing board, which is the whole point.

He also shows the packet-loss template: a configurable loss percentage, and sources that can be literal service names like DynamoDB or S3 (FIS resolves the IPs) or the domain of an external dependency such as a SaaS API.

## Who should watch

Teams running containers on ECS and Fargate who want to start chaos engineering with managed tooling, and anyone who wants to see the steady-state, hypothesis, experiment, observe loop done properly. If you're on Kubernetes or another cloud, the method still transfers.

## Related Conf42 talks

- [Cloud Chaos Engineering with AWS Fault Injection Simulator (FIS)](https://www.conf42.com/Chaos_Engineering_2023_Samuel_Baruffi_cloud_aws_fault_injection_simulator_fis) by Samuel Baruffi at Conf42 Chaos Engineering 2023, the earlier FIS walkthrough.
- [Enhancing Hypothesis Development Through Resilience Modeling](https://www.conf42.com/Chaos_Engineering_2024_Gunnar_Grosch_hypothesis_development_resilience_modeling) by Gunnar Grosch at Conf42 Chaos Engineering 2024, on writing hypotheses worth breaking.
- [Shifting left chaos testing](https://www.conf42.com/Chaos_Engineering_2023_Pablo_Chacin_shifting_left_chaos_testing) by Pablo Chacin at Conf42 Chaos Engineering 2023.

[Watch Sunil Govindankutty's talk](https://www.conf42.com/Chaos_Engineering_2025_Sunil_Govindankutty_network_resilience_experiments) or the [YouTube recording](https://youtu.be/L7tAN8bGqRo).

## Watch the talk

[Testing Network Resilience in Amazon ECS: Fault Injection Experiments on Fargate](https://www.conf42.com/Chaos_Engineering_2025_Sunil_Govindankutty_network_resilience_experiments) at Conf42 Chaos Engineering 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

# A good chaos experiment is one you expect to pass

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/ce2023/chaos-experiments-you-expect-to-pass

In short: Narender Gakka (AWS) at Conf42 Chaos Engineering 2023 on running chaos engineering as a program, from game day to pipeline

If you already know an experiment will break production, don't run it: go fix the bug. That is the rule Narender Gakka, Solutions Architect at AWS, puts near the start of his Conf42 Chaos Engineering 2023 talk, and the rest of it follows from there. Chaos engineering, in his framing, is a program of controlled experiments the system should tolerate, scaled across teams, and ending in automation. Randomly switching things off in prod is not on the list.

## What chaos engineering isn't

He opens by retiring the cartoon version: chaos engineering is not the thing that blows up production. AWS frames it with a shared responsibility model for resilience. AWS owns the resilience of the facilities, the network and the storage; you own where you put your EC2 instances, where your data lives and how you fail over. The questions he asks are the ones that keep architects up at night. What happens to your database when the Redis cache in front of it fails? Does injected latency between two microservices turn into a retry storm? Can you fail over to another Availability Zone, or another Region, inside your SLA?

The reason to answer them with experiments rather than good intentions is a line AWS likes to repeat. Gakka puts it this way: "You need mechanisms which come into play, and those mechanisms can be built using chaos engineering and the continuous resilience." He also cites Gartner's I&O leader's guide: 40% of companies would adopt chaos engineering as part of their DevOps initiatives in 2023, and the guide puts the reduction in unplanned downtime at 20%.

## Four prerequisites, and the fourth is the one people skip

Before the first experiment he wants four things in place:

- **Monitoring and observability.** Metrics alone are the known knowns; you need metrics, logs and traces correlated end to end (AWS X-Ray or an open source equivalent) so a CPU spike can be traced to a restarting Kubernetes node and a wall of HTTP 500s.
- **Organisational awareness.** A small central team builds common faults and guardrails, then the development teams run experiments themselves, because they already hold the IAM permissions and know their own workloads. Executive sponsorship makes it stick.
- **Real-world faults.** Bad deployments and expired credentials, infrastructure failures, data and state problems such as a database running out of disk, third-party dependencies like an identity provider, and the unlikely-but-possible loss of a whole Region.
- **Remediation.** Findings that touch resilience or security should outrank new features. As Gakka said at Conf42 Chaos Engineering 2023: "There's no point finding it, but not fixing it, right?"

## What does a well-written hypothesis look like?

The worked example is a payments workload on Amazon EKS across several Availability Zones, behind Route 53 and an Application Load Balancer, with Aurora and managed Kafka behind it. The experiment is a brownout: the point where clients give up waiting while the server keeps burning cycles on requests nobody will read.

The steady state is a business metric, not a CPU graph: transactions per second for payments, orders per second for retail, stream starts for streaming. The hypothesis is specific enough to fail. At 300 transactions per second, with 40% of the nodes terminated, 99% of API requests should still succeed and return within 100 milliseconds; nodes should come back within five minutes and pods should be scheduled and serving traffic within eight. The experiment template adds the duration, the fault isolation boundary and the alarms that stop and roll everything back.

## From a staging game day to a production canary

The execution flow checks the system is healthy, checks the experiment is still valid (someone may already have fixed the bug), then builds a control group and an experiment group from synthetic resources, so a fresh cluster with the same code takes the fault while the real one keeps serving customers. Load comes first, the fault second. The tool is AWS Fault Injection Simulator, which calls AWS APIs directly, integrates Litmus Chaos and Chaos Mesh for Kubernetes faults, and reaches EC2 through Systems Manager; its stop conditions are the CloudWatch alarms that define your steady state.

Production gets extra guardrails: no first runs at peak hours, tighter permissions, a changed fault isolation boundary, and a canary that moves a small slice of real traffic into the control and experiment groups before any fault is injected. Then a correction-of-error review, and finally pipelines, because faults do not wait for deploys.

## Who should watch

Teams who want to start chaos engineering on AWS and need the process more than the tooling: how to plan a first game day (he budgets one to three weeks of preparation), whom to invite, and how to write a hypothesis that can actually fail. It is a methodology talk with FIS as the tool, not a live demo.

## Related Conf42 talks

- Samuel Baruffi on [AWS Fault Injection Simulator](https://www.conf42.com/Chaos_Engineering_2023_Samuel_Baruffi_cloud_aws_fault_injection_simulator_fis) at the same event.
- Gunnar Grosch on [chaos for serverless with AWS FIS](https://www.conf42.com/Chaos_Engineering_2022_Gunnar_Grosch_serverless_aws_fault_injection_simulator).
- Mandi Walls on [game days and chaos engineering](https://www.conf42.com/Incident_Management_2022_Mandi_Walls_game_days_chaos_engineering).

[Watch Narender Gakka's talk](https://www.conf42.com/Chaos_Engineering_2023_Narender_Gakka_building_confidence_aws)

[Watch the talk on YouTube](https://youtu.be/o7lsPRXzPII).

## Watch the talk

[Building confidence through chaos engineering on AWS](https://www.conf42.com/Chaos_Engineering_2023_Narender_Gakka_building_confidence_aws) at Conf42 Chaos Engineering 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

# A first chaos engineering talk on AWS, from Chaos Monkey to an AZ failure

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/ce2023/chaos-engineering-101-on-aws

In short: Shirisha Vivekanand (AWS) at Conf42 Chaos Engineering 2023 on chaos engineering basics and FIS experiments for CPU stress and AZ failure

If your team has heard the phrase chaos engineering but never run an experiment, this is a good place to start. Shirisha Vivekanand, Solutions Architect at AWS, used a Conf42 Chaos Engineering 2023 talk to cover the what, why and how of the discipline, a short history of its tools, and two AWS Fault Injection Simulator experiments on a three-tier ECS application: CPU stress and the loss of half the EC2 fleet.

It is an introductory talk, and honest about it. Seasoned chaos engineers will recognise every slide; teams on AWS looking for the first step get a clear map.

## Why does AWS frame chaos as Well-Architected advice?

Vivekanand starts with Werner Vogels' line that everything fails all the time, and with the AWS Well-Architected Framework's six pillars: operational excellence, security, reliability, performance efficiency, cost optimisation and sustainability. Three matter here, and the reliability pillar spells the practice out: run tests that inject failures regularly into pre-production and production environments. Chaos engineering is AWS's own advice, written down.

The business case is the cost of downtime. For Amazon.com's retail business, Vivekanand notes, even a few minutes of outage can hit revenue hard. "Waiting for the next costly outage is not an option," Vivekanand said at Conf42 Chaos Engineering 2023. The alternative is to cause the failure yourself, in working hours, rather than let it find you at 3 a.m. on a weekend.

## What does an experiment look like?

Five phases: understand the steady state, form a hypothesis, run the experiment (usually by injecting faults), verify the results, and improve. The events worth simulating fall into three groups: hardware failures such as a server dying, software failures such as malformed responses, and non-failure events like a traffic spike or a scaling event. Anything that can disturb the steady state is fair game.

## Where did the tools come from?

The history tour is short and useful for newcomers. Netflix built Chaos Monkey around 2010 and the Simian Army added failure modes in 2011. Chaos Toolkit arrived in 2017 with an open API for developers and CI/CD integration, and Chaos Mesh brought experiments to Kubernetes in 2019 without changing the application's deployment logic. Kolton Andrus, who had built fault injection at Amazon, co-founded Gremlin, a hosted failure-as-a-service platform for hosts, containers, functions and Kubernetes primitives. Then there is AWS Fault Injection Simulator, with actions, targets (often picked by tags), experiment templates and stop conditions to keep the blast radius in check.

## Two experiments on a three-tier app

The test bed is a multi-AZ application: an Internet gateway, an Elastic Load Balancer in front of a web tier on ECS, another load balancer in front of an ECS application tier, and Amazon Aurora underneath.

**CPU stress.** Hypothesis: if CPU on a compute resource is under stress, the website stays available thanks to the system's built-in capacity. The FIS template uses a prebuilt action that runs an AWS Systems Manager command under the hood; you type start to confirm and watch the spike on the ECS monitoring dashboard or a custom one. Network packet loss works the same way through SSM.

**Availability zone failure.** The second experiment mimics losing an AZ by removing it from the auto scaling group's configuration and triggering a database failover. Hypothesis: terminating 50% of the EC2 instances across the web and application tiers does not hurt availability, and auto scaling brings capacity back. You watch healthy hosts drop in the ECS cluster, instances terminate and reappear in EC2, the auto scaling group count dip and recover, and the user's view through a CloudWatch Synthetics canary probing the endpoints.

## Once is not enough

The closing point is the one most teams miss. Recovery designs rest on assumptions that age: a replication job that finishes within the steady-state window today may not once the data grows. So run experiments regularly, bring in people who do not know the system for game days, wire tests into CI/CD starting with staging, and do not trust manual runbooks that silently go stale. She ends on Casey Rosenthal and Nora Jones: chaos engineering is about making the chaos already in the system visible.

## Who should watch

Teams on AWS new to chaos engineering, architects who want the Well-Architected angle to pitch it internally, and anyone who needs a short history of the tools. If you have already run FIS in anger, you know most of this.

## Related Conf42 talks

- Samuel Baruffi on [AWS Fault Injection Simulator in depth](https://www.conf42.com/Chaos_Engineering_2023_Samuel_Baruffi_cloud_aws_fault_injection_simulator_fis) at the same event, with a live instance kill.
- Gunnar Grosch on [serverless chaos with FIS](https://www.conf42.com/Chaos_Engineering_2022_Gunnar_Grosch_serverless_aws_fault_injection_simulator) at Conf42 Chaos Engineering 2022.
- Rain Leander on [when Gremlins play with cockroaches](https://www.conf42.com/Chaos_Engineering_2022_Rain_Leander_when_gremlins_play_with_cockroaches_a_chaos_experiment) at Conf42 Chaos Engineering 2022.

[Watch Shirisha Vivekanand's talk](https://www.conf42.com/Chaos_Engineering_2023_Shirisha_Vivekanand_building_resilience)

[Watch the talk on YouTube](https://youtu.be/lpm2IK0N1nQ).

## Watch the talk

[Building Resilience through Chaos Engineering](https://www.conf42.com/Chaos_Engineering_2023_Shirisha_Vivekanand_building_resilience) at Conf42 Chaos Engineering 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

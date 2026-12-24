# Keep the EC2s, fix everything around them

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/cloud2024/fargate-would-cost-473-percent

In short: Dmytro Hlotenko (APA-IT Informations Technologie) at Conf42 Cloud Native 2024 on modernising a working AWS app without rearchitecting it

You inherit an AWS workload that works. The tempting move is a rewrite onto containers-as-a-service; Dmytro Hlotenko, Cloud Engineer at APA-IT Informations Technologie in Vienna, priced that option for his app at Conf42 Cloud Native 2024 and found Fargate would cost 473% of the plain EC2 baseline. So he kept the EC2s and rebuilt everything around them: spot fleets, a baked-image pipeline, GP3 drives and Aurora Serverless v2, with no developer time spent on the database move.

The app is MediaContact-Plus, the press-release distribution service of the Austrian press agency's tech arm: 50,000 journalist and blogger contacts, over 750,000 sends a month through Amazon SES, a 97% delivery rate. It was the company's first cloud deployment, running since 2021, and he took it over rather than built it.

## What did the inherited setup look like?

A vanilla deployment, in his words. Docker containers on on-demand EC2, a single RDS instance, no automation, health checks that only hit the load balancer, no secrets management, no WAF, and redeploys by ClickOps. His slide caption for the single RDS: a single point of failure. A new node took about 500 seconds to boot and join service.

His rule for changing it was social before technical: don't scare the developers. The baseline they knew (Docker on hosts) stayed; the improvements happened on the cloud side, transparently. Before touching anything he talked to the solutions architect who built it, read CloudWatch metrics and Insights, load-tested with Apache JMeter, Selenium and Robot Framework, and broke things on purpose with AWS Fault Injection Service to find the monitoring blind spots.

## Why not ECS, EKS or Fargate?

He likes ECS on Fargate and recommends it as a first choice for new apps. The numbers for this one, relative to bare on-demand EC2 in an auto scaling group at 100%: a Savings Plan brings it to 62%, a spot fleet to 51%, EKS with EC2 workers to 140%, and Fargate with the same vCPU and memory to 473%. "If I would take the fargate for our application my product owner would kill me," Dmytro Hlotenko said at Conf42 Cloud Native 2024.

There were non-price reasons too: the team wanted control of the host for data processing rules, wanted to stay portable back to their own data centres, and the workload was memory, I/O and network heavy while the CPU idled. Graviton got a fair hearing and a pass for now: dependencies, AVX instructions, monitoring agents and a Jenkins pipeline that would all need reworking mid-project.

## How do you make spot instances boring?

One on-demand instance (covered by a Savings Plan) always serves traffic; the extra business-hours capacity comes from spot instances in separate auto scaling groups behind the same load balancer. The application knows where it runs: database migrations and long batch jobs go to the on-demand node, short interruptible work goes to spot. The two-minute interruption notice is enough to finish or checkpoint. Scheduled scaling adds nodes before the morning peak, and a warm pool keeps pre-baked instances ready.

The boot time fix was EC2 Image Builder in a pipeline of EventBridge, Step Functions, Lambda, SNS and SQS. A new release, a critical Amazon Inspector finding (that one skips the change process) or a fresh Red Hat image triggers a rebuild with updated dependencies, automated tests, then a change request; on approval a Lambda swaps the launch template, respecting business hours. Docker images are cached on the AMI and hot shared data sits on EFS. ClickOps became CDK.

## Which database settings bite first?

The RDS console wizard can hand you a GP2 volume, and a small GP2 drive running out of burst credits shows up as huge I/O waits and an app that is simply down. GP3 gives consistent performance on small drives and costs less. Check encryption while you're there, and watch swap: on GP2, swapping burns the same credits the database needs.

RDS Proxy cut multi-AZ failover by 79% in his test (five minutes to one) but does nothing for read-write performance. Read replicas meant asking developers to re-engineer, and they had no budget. Aurora Serverless v2 gave the same performance for about 35% less, because it stops paying for an idle database overnight. A provisioned instance, he said, is "basically like to have the heating switched on when nobody is living for the months in the apartment." The migration was a snapshot plus an endpoint change, made painless by a Route 53 private hosted zone so nobody's connection strings moved.

## Who should watch?

Cloud engineers handed someone else's working AWS account, and anyone about to propose Kubernetes for a three-container app. It is AWS-specific and dense with service names; the transferable part is the order of operations: observe, talk to people, price the options, then change what the developers won't notice.

## Related Conf42 talks

- Shelby Spees on [Graviton2 at Honeycomb](https://www.conf42.com/Cloud_Native_2021_Shelby_Spees_graviton2_honeycomb_infra_spend_highestvolume_service), the case for ARM when you can plan for it.
- Samuel Baruffi on [AWS Fault Injection Simulator](https://www.conf42.com/Chaos_Engineering_2023_Samuel_Baruffi_cloud_aws_fault_injection_simulator_fis).
- Gunnar Grosch on [fault injection for serverless on AWS](https://www.conf42.com/Chaos_Engineering_2022_Gunnar_Grosch_serverless_aws_fault_injection_simulator).

[Watch Dmytro Hlotenko's talk](https://www.conf42.com/Cloud_Native_2024_Dmytro_Hlotenko_aws_quest_excellence)

[Watch the talk on YouTube](https://youtu.be/fiBcBJjE8bs).

## Watch the talk

[Journey Beyond: AWS Quest for Excellence](https://www.conf42.com/Cloud_Native_2024_Dmytro_Hlotenko_aws_quest_excellence) at Conf42 Cloud Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

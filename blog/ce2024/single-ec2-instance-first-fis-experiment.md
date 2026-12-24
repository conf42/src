# One EC2 instance, one FIS experiment, one obvious lesson

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/ce2024/single-ec2-instance-first-fis-experiment

In short: Kiranpreet Chawla (AWS) at Conf42 Chaos Engineering 2024 on tying chaos engineering to AWS Well-Architected with a first Fault Injection Simulator experiment

The quickest way to learn that a single instance is a single point of failure is to stop it on purpose. Kiranpreet Chawla, Solutions Architect at AWS, did exactly that in her [Conf42 Chaos Engineering 2024 talk](https://www.conf42.com/Chaos_Engineering_2024_Kiranpreet_Chawla_resilient_apps): she ties chaos engineering to the AWS Well-Architected Framework, then walks through a first AWS Fault Injection Simulator (FIS) experiment in the console, fixes what it exposes, and runs it again.

It is a beginner's talk, and a tidy one. If you have never clicked through FIS, this is the short version.

## Where does chaos engineering sit in Well-Architected?

Well-Architected has six pillars: operational excellence, security, reliability, performance efficiency, cost optimization and sustainability. Kiranpreet focuses on three of them, operational excellence, reliability and performance efficiency. The link to chaos is explicit: the reliability pillar recommends running tests that inject failures regularly into pre-production and production. That practice is chaos engineering, which she defines as stressing an application with disruptive events, watching how it responds and making improvements.

The point is control, not vandalism. "It is about breaking things in a controlled environment through well planned experiments," Kiranpreet Chawla said at Conf42 Chaos Engineering 2024. Run it during working hours, not as a surprise at the weekend.

## The phases, and the questions after the experiment

She covers the loop: steady state, hypothesis, run experiment, verify, improve. Start in staging, earn trust, then move toward production. The verify step comes with a good list of questions to take into any review: what happened, what was the customer impact, did the notification carry enough to investigate, what could have reduced our time to detect or time to remediate by 50%, can this apply to similar systems, and how could incident response improve.

## FIS in four nouns

FIS is AWS's managed chaos service, built around safeguards that watch the blast radius and stop an experiment when alarms fire. Four components: an **action** (the fault), a **target** (a resource, or resources matched by criteria such as tags), an **experiment template** (actions, targets and stop conditions) and the **experiment** you start from a template. One template can run across several environments.

## The demo: an internal app goes public

The scenario: management decides an internal messaging app, never built to best practice, should go public. It runs on one EC2 instance and one RDS instance in a single Availability Zone, behind an Application Load Balancer, inside an Auto Scaling group. The load balancer is there even for one instance, for health checks and to make adding instances easy later.

Hypothesis one: if the only instance is stopped and started, the app stops accepting requests but recovers quickly. In the console she creates a template with the EC2 stop-instances action, targets the instance, and starts it. The site goes down, the instance comes back, the site comes back. She notes you would not normally run an experiment you know will cause an outage; this one is non-production and deliberate.

Two findings come out. There was no alarm telling anyone the app had stopped answering, so she adds a CloudWatch Synthetics canary. And one instance is a liability, so the Auto Scaling group now runs several. Hypothesis two: if one instance in the group is stopped and started, the app keeps serving clients, because the load balancer sends traffic to the healthy ones. Next steps she suggests: spread across Availability Zones, make RDS highly available, add CI/CD.

## Who should watch

Engineers new to chaos engineering on AWS, or anyone who needs a short internal explainer of how FIS templates, actions and targets fit together. If you already run FIS in pipelines, the other AWS talks at this event go deeper.

## Related Conf42 talks

- Bent Krause and Oliver Steenbuck on [an Availability Zone disruption with FIS on EKS](https://www.conf42.com/Chaos_Engineering_2024_Bent_Krause_Oliver_Steenbuck_chaos_cloud), from the same event.
- Samuel Baruffi on [AWS Fault Injection Simulator](https://www.conf42.com/Chaos_Engineering_2023_Samuel_Baruffi_cloud_aws_fault_injection_simulator_fis) at Conf42 Chaos Engineering 2023.
- Gunnar Grosch on [serverless chaos with FIS](https://www.conf42.com/Chaos_Engineering_2022_Gunnar_Grosch_serverless_aws_fault_injection_simulator) at Conf42 Chaos Engineering 2022.

[Watch the talk on YouTube](https://youtu.be/nkEIsHJuWmo).

## Watch the talk

[Resilient and well-architected apps with chaos engineering](https://www.conf42.com/Chaos_Engineering_2024_Kiranpreet_Chawla_resilient_apps) at Conf42 Chaos Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

# Backups aren't a DR plan, and an untested DR plan isn't either

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/ce2022/disaster-recovery-plans-need-fire-drills

In short: Kyle Shelton (AWS) at Conf42 Chaos Engineering 2022 on picking a DR strategy from RTO and RPO, then proving it with chaos experiments

A disaster recovery plan you've never exercised is a document, not a capability. At Conf42 Chaos Engineering 2022, Kyle Shelton, a chaos and reliability engineering builder at AWS, makes the case for choosing a DR strategy by cost and risk, then using chaos engineering to run the fire drills that prove it works before the next big service event does it for you.

He has the background for the metaphor: in the Navy, he says, firefighting exercises were constant, because you practise for the day you actually need to put out a fire.

## High availability and disaster recovery are different jobs

He opens by separating two things teams often blur. High availability improves uptime by removing single points of failure and adding redundancy. Disaster recovery is the set of plans and policies that bring workloads back when things go down anyway. Backups alone don't count as a DR plan; DR has to be clearly defined and practised often.

Resilience in the cloud also works differently from on-prem. He recalls building applications at Verizon in a 40/40 distributed model so nothing ran above 40% capacity. In the cloud, you plan instead for specific failures: an instance stop or start, instance degradation, an availability zone problem, a service event, or a regional event like the one AWS had in December 2021.

## Which DR strategy do your RTO and RPO buy?

Everything starts with two numbers. Recovery time objective (RTO) is the acceptable delay between interruption and restoration. Recovery point objective (RPO) is the maximum acceptable time since the last recovery point, in other words how much data you can afford to lose. From there he walks up the cost ladder:

- **Backup and restore**: back up data and applications to the DR region and restore when needed. Fine when recovery can take hours, up to 24.
- **Pilot light**: the critical core always runs in the DR region, ready to scale to full production. Works when RPO is in minutes.
- **Warm standby**: a reduced but fully functional copy always running, scaled up on recovery. More expensive.
- **Active-active**: the workload serves traffic in multiple AWS regions, RPO near zero and RTO in seconds, with users and data kept in sync and traffic shifted by Route 53 or Global Accelerator. The most expensive, reserved for the most critical workloads.

The criticality of the workload decides where you sit. Safety-related systems get a very different answer from an internal report generator.

## Start with an instance, not a region

His chaos advice is conservative by design. Test regularly in non-production as part of the integration and deployment lifecycle, and when you touch production, don't make the service unavailable for customers. Start small, by stopping instances or failing a host, then work up to availability zone failures and only later to regional ones. Isolate failures, know your risk appetite, and always have a backout and rollback plan.

Then quantify. How long until the failure is detected and someone is notified? Should the status page change? How long does auto-recovery take, and is it partial or full? Kyle Shelton said at Conf42 Chaos Engineering 2022 that "if you have a recovery objective of ten minutes and your auto recovery takes 20, then you're going to have to go back to the drawing board".

## Every escalation should end with a runbook

Experiments feed post-incident reviews, which AWS calls COEs (correction of errors): blameless, structured, with the event, the impact, five whys, the observability data to back it up, and corrective actions someone actually follows through on. In one SRE role he met NOC engineers every two weeks to go over each escalation and write a runbook for it, so no repeat escalation should arrive without one. Anything that keeps coming back and needs a human is toil to automate.

## Put fault injection in the pipeline

To get started, he suggests recurring experiments run like other machine-led tests (unit, regression, integration, load), placed late in the CI/CD pipeline because fault injection needs longer runtimes to collect enough data. The reasoning for automating it is the best line of the talk: it's easy to slow down the pipeline to run only once a year, but hard to speed up a manual process to run it many times a day. He points to an AWS chaos engineering workshop that uses the CDK to build the infrastructure, the pipeline and the fault injection from a single repository so all the parts are versioned together.

## Who should watch

Teams that have a DR document and a vague feeling it might work. The talk is short and strategic: no live demo, but a clear framework for matching DR spend to RTO and RPO and a sensible order for introducing failure.

## Related Conf42 talks

- Ryan Guest on [cloud architecture that embraces failover](https://www.conf42.com/Chaos_Engineering_2021_Ryan_Guest_cloud_architecture_embracing_failover) at Conf42 Chaos Engineering 2021.
- Lerna Ekmekcioglu and Jack Iu on [multi-region Terraform deployments](https://www.conf42.com/Chaos_Engineering_2022_Lerna_Ekmekcioglu_Jack_Iu_multi_region_terraform_deployments_with_terraform_b), from the same event.
- Kyle Shelton again on [a risk-averse culture](https://www.conf42.com/Chaos_Engineering_2024_Kyle_Shelton_risk_averse_culture) at Conf42 Chaos Engineering 2024.

[Watch Kyle Shelton's talk](https://www.conf42.com/Chaos_Engineering_2022_Kyle_Shelton_disaster_recovery_preparedness)

[Watch the talk on YouTube](https://youtu.be/9den8fe82ck).

## Watch the talk

[Disaster Recovery preparedness using Chaos Engineering](https://www.conf42.com/Chaos_Engineering_2022_Kyle_Shelton_disaster_recovery_preparedness) at Conf42 Chaos Engineering 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

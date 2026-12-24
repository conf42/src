# What chaos experiments actually find, and what to do with it

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/ce2022/what-chaos-experiments-actually-find

In short: Vishnu Vardhan Chikoti (Fanatics) at Conf42 Chaos Engineering 2022 on the weaknesses chaos experiments keep exposing and how to fix and share them

Most chaos engineering talks stop at the moment the fault is injected. At Conf42 Chaos Engineering 2022, [Vishnu Vardhan Chikoti](https://www.conf42.com/Chaos_Engineering_2022_Vishnu_Vardhan_Chikoti_utilising_results_from_chaos_experiments), Senior SRE Manager at Fanatics, covers the bit after: the weaknesses that four or five years of experiments kept turning up, how to get the fixes prioritised, and why the results need to travel beyond the team that ran them.

He brings 17 years across investment banking, product development and SRE (Goldman Sachs, Bank of America and DBS among them), and co-wrote Hands-On Site Reliability Engineering. The talk is a practitioner's checklist rather than a tool demo.

## Why the tool is the easy part

Engineers reach for a tool first. His advice is to think about scope before you pick one. A tool that works for one team may not cover the whole organisation, because runtimes vary (VMs, on-prem, cloud, Kubernetes), architectures vary in how they handle HA and replication, and each service implements the standard patterns to a different level of maturity. A result from one blast radius doesn't automatically carry over to another set of applications.

Then come the policies: what the infrastructure team allows, which experiments security permits, and how runs fit change and incident processes. A tool's capability means little if policy forbids using it.

He runs through the options, from Chaos Monkey and the Simian Army to Chaos Monkey for Spring Boot (add it to the pom and faults start appearing), Alibaba's ChaosBlade with JVM-level faults, Pumba for Docker, Chaos Mesh, Litmus and chaoskube for Kubernetes, T-Mobile's Monarch for Cloud Foundry, VMware's Mangle and the Chaos Toolkit. Under the hood, he notes, most of them lean on the same operating system features.

## What do experiments actually expose?

The core of the talk is a list of findings, which doubles as a list of hypotheses worth testing:

- **Reconnect failures**: the database blips and the app never reconnects, or hangs.
- **Timeouts**: inject network delay and see whether the UI shows a proper message or a bare error page.
- **Crashes** in a service, UI or mobile app under the injected condition.
- **Primary election and split brain**: take the primary down and check a replica gets promoted; cut the network between them and see whether a replica wrongly promotes itself. His fix is three nodes, so a replica can check with its peer that the primary is still alive.
- **Autoscaling and HA**: under CPU pressure or lost instances, does capacity come back?
- **Exception handling**: a buy that succeeded on the server but failed on the way back leaves the user guessing what happened.

Then the second-order checks. Was the error logged in your observability data? Did a monitor fire? Did the alert go through the right channel: message, email or page? Did the errors count against the error budget? Did auto recovery trigger and bring the instance back? He has seen teams with observability set up and no monitors on top.

## One fault at a time

Vishnu Vardhan Chikoti said at Conf42 Chaos Engineering 2022: "if you inject too many failures parallel at the same time, you don't know what went wrong and what would have actually caused it."

A good rule for anyone tempted to make the first game day a grand finale.

## How do the fixes get done?

A weakness found by an experiment lands in the technical backlog, where it competes with features. His answer is to size it by imagining the same failure across the whole estate instead of the small blast radius you tested. Modest issues fit in the 20% of a sprint set aside for tech work; bigger ones justify more than that.

Finally, share. Write up which experiments ran, what the system did and what you changed, because the same architecture patterns are usually copied across the enterprise, and the bug you found in one service is probably waiting in several others.

## Who should watch

Teams that have run a few experiments and wonder what to do with the results, and SRE leads building a chaos practice across many teams. If you have never injected a fault, start with the basics first and come back.

## Related Conf42 talks

- Sakshyam Shah on [steady states and developing hypotheses](https://www.conf42.com/Chaos_Engineering_2022_Sakshyam_Shah_steady_states_developing_hypotheses) at the same event.
- Ricardo Castro on [alerting, SLOs and error budget policies](https://www.conf42.com/Site_Reliability_Engineering_2022_Ricardo_Castro_alerting_slos_error_budget_policies) at Conf42 SRE 2022.
- Vishnu Vardhan Chikoti's own [enterprise SRE adoption framework](https://www.conf42.com/Site_Reliability_Engineering_2021_Vishnu_Vardhan_Chikoti_enterprise_SRE_adoption_framework) at Conf42 SRE 2021.

[Watch the talk on YouTube](https://youtu.be/H4ZqAkOfTcw).

## Watch the talk

[Learnings from Chaos experiments](https://www.conf42.com/Chaos_Engineering_2022_Vishnu_Vardhan_Chikoti_utilising_results_from_chaos_experiments) at Conf42 Chaos Engineering 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

# A chaos finding nobody can price will not win the budget

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/ce2024/chaos-experiments-to-revenue

In short: Tejendra Bhandari (Nokia) at Conf42 Chaos Engineering 2024 on turning chaos experiments into reusable pools and putting a revenue figure on what they find

Plenty of teams run chaos experiments and collect insights. Far fewer turn those insights into a number a business owner cares about. At Conf42 Chaos Engineering 2024, Tejendra Bhandari, Cloud Security Architect at Nokia, talks to the presales engineers, architects and champions who have to sell chaos engineering inside organisations new to it, and his answer is to build a pool of reusable experiments, automate them, and translate every finding into money or effort saved.

It is a strategy talk with no demo, drawing on his work across media, medical and delivery domains. The ideas are general; the value is in the order he puts them in.

## Where should a chaos programme start?

Start from business requirements, even when the business does not know them yet. Is the goal resilience, fewer outages, something else? Then find the team with the widest view: not necessarily one with the whole organisational picture, but one that works with many other teams and can act as a platform owner. Ask them for the most painful area, because there always is one, and point your first experiments there.

When you have no access to the business or no information about the platform, start in whatever environment the organisation allows, with the most common and easiest experiments, to learn how the infrastructure and network behave.

## How do experiments cross domains?

Bhandari's multi-domain idea is grouping by platform. If you ran experiments on AWS and got insights, multiply them across everything else that runs on AWS, treat similar platforms as one bucket, and build a strategy for that bucket. Experiments should be agile enough that another team can make a small change and run them against their own service, even in a different domain of the same organisation.

Visibility is part of the work. Write up the impact of each run as an artifact, publish it across the organisation, and publish it more than once. Teams using the same platform every day may not know the failures they are exposed to until they read about someone else's.

## How do you get teams to adopt them?

Make them generic, then make them easy. Hand out experiments to run on services manually at first, then turn them into automation-pipeline use cases so nobody has to edit anything; they just run it and read the output. The easier it is, the fewer conflicts and the more teams join in, until the pool of use cases feeds itself.

From there, depth: chain experiments that hit infrastructure, then the network layer, then the API or application layer, and you get an end-to-end result instead of three isolated ones.

## How does a chaos finding become a revenue number?

"Then the most important part is conversion of these use cases into revenue," Tejendra Bhandari said at Conf42 Chaos Engineering 2024. His illustration: an application behind a load balancer that looks perfectly healthy. A chaos run on the load balancer shows that transactions are being rejected during a high-availability switchover, something the team had not spotted. Report it as a share of rejected transactions during failover, translate that into dollars at risk on a peak sales day, and add the person-days it would take to fix the problem during a production outage. That number gets mapped to the use case and its outcome, and that is what wins the next business conversation.

Once the use cases run automatically in a CI/CD pipeline, every run produces outcomes you can keep mapping to effort or revenue.

## Open source or a licensed tool?

He gets this question often, and his answer is that it depends on your experiments. Begin manually, using open source tools and communities to find experiments others have already tried, then curate your own. Once you have a pool of experiments, decide whether a licensed tool is worth it, based on your business requirements and the technology you have already invested in.

## Who should watch?

Engineers and presales people who need to justify a chaos programme to a business audience, and champions in organisations where nobody has run an experiment yet. If you want tooling detail or a worked architecture, look elsewhere; this is about framing and rollout.

## Related Conf42 talks

- Andrew Benoit on [selling your company on chaos engineering](https://www.conf42.com/Chaos_Engineering_2024_Andrew_Benoit_selling_company), at the same event.
- Kyle Shelton (Toyota) on [chaos engineering in a risk-averse culture](https://www.conf42.com/Chaos_Engineering_2024_Kyle_Shelton_risk_averse_culture), at the same event.
- Dhiraj Kumar Jain (AWS) on [chaos engineering for developers](https://www.conf42.com/Chaos_Engineering_2024_Dhiraj_Kumar_Jain_developers_breaking_systems), at the same event.

[Watch Tejendra Bhandari's talk](https://www.conf42.com/Chaos_Engineering_2024_Tejendra_Bhandari_multidomain_scenarios)

[Watch the talk on YouTube](https://youtu.be/Re9sA6aW5iE).

## Watch the talk

[Chaos multi-domain scenarios and its business impacts](https://www.conf42.com/Chaos_Engineering_2024_Tejendra_Bhandari_multidomain_scenarios) at Conf42 Chaos Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

# Every outage is a chaos exercise you didn't schedule

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/ce2020/walmart-chaos-engineering-adoption-maturity-model

In short: Vilas Veeraraghavan (Walmart Labs) at Conf42 Chaos Engineering 2020 on the homework, maturity model and mistakes behind chaos engineering adoption at Walmart

Getting teams to run chaos experiments is harder than running them. At Conf42 Chaos Engineering 2020, [Vilas Veeraraghavan](https://www.conf42.com/Chaos_Engineering_2020_Vilas_Veeraraghavan_resilience_adoption), Director of Engineering at Walmart Labs, explained how Walmart built the ramp: price every incident, do the observability and playbook homework first, gate experiments behind a five-level maturity model, and stop appointing designated chaos practitioners.

This is not a tooling talk. It's a field report on adoption, including the parts that went wrong, from someone whose blast radius is very large.

## Why does scale change the conversation?

Veeraraghavan opens with the numbers that make any disruption expensive: more than 11,000 stores running on Walmart software, annual revenue above half a trillion dollars, and 270 million people transacting across stores and the website in a week.

Walmart set some truths before any experiment. Reliability is no longer a function of redundancy and over-scaled hardware. In a hybrid cloud, the cloud provider is an external dependency and a reliability risk, whatever its guarantees. Scheduled downtime is no longer acceptable. And users can lose trust in a brand after one bad experience, sometimes for good.

## Start with the outages you already had

The sales pitch to teams was simple: you're already doing chaos engineering, just badly. "We realized that every outage was essentially a chaos exercise that was completely unintentional, but was happening nonetheless and was causing people to be reactive," Vilas Veeraraghavan said at Conf42 Chaos Engineering 2020.

So they calculated a cost per incident, walked through the whole path (page, ticket, triage, escalation to a subject matter expert, fix, deploy), and broke it down by quarter to see trends. The target is to stop incidents at the third step: give the on-call engineer enough information to resolve it at initial triage, before it becomes an escalation.

## The homework comes before the first experiment

Two prerequisites, both non-negotiable in his view:

- **Observability.** Logging alone, Splunk and Kibana dashboards included, isn't enough. You need second-level metrics that show deltas and trends, plus alerts. His test: can an on-call engineer narrow down an issue within the SLA of a P1?
- **On-call playbooks.** A disaster recovery failover playbook, each service's critical dependencies defined, a playbook or automated fallback for every critical dependency failure, and non-critical dependencies listed with the thresholds where they start to hurt (an async log shipper slowly filling the disk, say). "Having a playbook is not the answer. Testing a playbook continuously is the answer."

He notes that doing the homework surfaces gaps on its own, before anyone injects a fault.

Then production-like load generation, build or buy with no preference, because a failure injection test is pointless if you can't characterise behaviour under real traffic. Do no harm: rehearse in pre-prod with production-shaped load and move to prod once you're confident. And invest in CI/CD, including a profiling stage and an inference layer that feeds production signals back into the pipeline.

## A maturity model, not a free-for-all

Walmart didn't let teams just turn up and run chaos tests. A maturity model from level one to level five sets requirements per level, which builds the team's confidence and management's confidence in the team. The payoff he describes is support cost: at level one, a five-digit dollar figure per minute of incident; at level five, a few hundred dollars per minute, with a couple of engineers reading good observability instead of a crowd guessing what to shut down.

They also built their own tooling, Resiliency Doctor, because the ecosystem hadn't produced the killer product yet. And they invested in people: training, certifications, brown bag sessions, blameless postmortems, and "carrots, not sticks".

## What went wrong

The most useful section is the don'ts:

- **Vanity positions.** A designated chaos practitioner or resiliency expert shifts the responsibility to one person. Every engineer needs to feel empowered to run exercises.
- **Partial participation.** Exercises need the team's dependencies and the SRE and support teams signed up, not just the team itself.
- **Assuming instead of verifying.** Ask a team whether they can find an issue in 15 minutes and they will say yes. No team, he says, is as well instrumented as it thinks.
- **Imposing one resilience metric.** Goals differ per team and application. A central metric that meant nothing to teams was, in his words, a painful learning.

And teams are never ready at first. Let them fail, but not in prod.

## Who should watch

Engineering managers and platform or SRE leads trying to take chaos engineering from one enthusiastic team to a whole organisation. If you need a slide of reasons to convince finance, the incident-cost framing is the one to borrow.

## Related Conf42 talks

- [Chaos Engineering: Getting out of the Starting Blocks](https://www.conf42.com/Chaos_Engineering_2020_Adrian_Hornsby_getting_out_of_the_starting_blocks) by Adrian Hornsby at Conf42 Chaos Engineering 2020, on the same adoption problem from the AWS side.
- [Who is responsible for Chaos?](https://www.conf42.com/Chaos_Engineering_2020_Joyce_Lin_who_is_responsible_for_chaos) by Joyce Lin at Conf42 Chaos Engineering 2020.
- [Enterprise SRE adoption framework](https://www.conf42.com/Site_Reliability_Engineering_2021_Vishnu_Vardhan_Chikoti_enterprise_SRE_adoption_framework) by Vishnu Vardhan Chikoti at Conf42 Site Reliability Engineering 2021.

[Watch the talk on YouTube](https://youtu.be/4VosMeJlvWA).

## Watch the talk

[Journey To Resilience: Building the Ramp to accelerate The Adoption of Chaos Engineering Practices](https://www.conf42.com/Chaos_Engineering_2020_Vilas_Veeraraghavan_resilience_adoption) at Conf42 Chaos Engineering 2020.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

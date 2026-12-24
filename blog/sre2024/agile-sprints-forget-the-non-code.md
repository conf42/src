# Agile sprints ship code; reliability lives in everything else

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/sre2024/agile-sprints-forget-the-non-code

In short: David Argent (Salesforce) at Conf42 SRE 2024 on how Agile's short-term focus hurts online services, and what to lock in before the first sprint

A control plane that can replace one host at a time is fine, right up until it runs a 10,000-node database. David Argent, Senior SRE at Salesforce and a veteran of Microsoft and Amazon, opened his Conf42 SRE 2024 talk with that war story, then spent half an hour on why Agile's short planning cycles quietly produce exactly this kind of design, and how to keep the benefits without becoming what he calls an Agile victim.

His core point: Agile is a set of principles, not a methodology, and favouring working software over documentation or change over plans does not mean ignoring architecture, failure modes or everything that isn't code.

## How do Agile teams set themselves up to fail?

Argent builds it as a failure curriculum. Failure 101 is having no definition of success: if you can't measure what makes people use the product, or what would make you stop building it, you can't tell whether you delivered. Failure 201 is not planning for success. Features rarely live in a vacuum, and behind them sits a long list of invisible requirements: data integrity, security, a zero-downtime deployment profile, performance and scalability floors, monitoring, incident management, disaster recovery.

Failure 301 is not planning for Murphy. "There is no such thing as a safe change," Argent said at Conf42 SRE 2024, and he has the scars to show it: a change aimed at non-production, carrying a default config value that filtered through to production and took it down. Partners, networks, hardware, power and cooling will all fail you at some point. Planning for failure is not enough either; he wants teams to know how to recover from a complete outage, because coming up cold with empty caches while live traffic keeps arriving is a different beast from a partial outage. He cites Prime Day 2018, carrying the pager for a database service, as the place he learned that.

## What should you decide before writing code?

The cheapest place to change something is before the first line exists. His design checklist has three parts.

**Anticipate failure.** Define what is acceptable and stop there: "Each nine is somewhere in the ballpark of an order of magnitude more expensive than the one that came before it." If you need four nines, don't build five; if the target is 200 ms, don't engineer for 25. Design for fast recovery, measure everything, automate responses (cranky, sleep-deprived SREs help nobody), plan for being 100% hard down, and build degraded modes, because serving some traffic beats serving none. Layer your security so attackers face more than one hurdle.

**Anticipate success.** He argues "the most dangerous thing for an online service is being embarrassingly successful." Leave the hooks to scale by a couple of orders of magnitude, prefer architectures that scale components independently, avoid processes that scale linearly with people (manual customer onboarding is his example), and know which traffic is high-value enough to protect when resources are tight.

**Anticipate change.** Put APIs and abstractions between business logic and its callers, assume zero-downtime upgrades must be possible, and prefer loose coupling wherever you can afford the asynchrony.

## One-way doors versus two-way doors

The tactics section pairs two rules that look contradictory. Delay non-critical decisions as long as possible, so you learn more about the problem before committing. But get the critical architecture right the first time: scalability, availability, performance, security and data integrity are expensive or impossible to retrofit, and security is the poster child for being bolted on at the last second. If your architecture can't support your customer scenarios, he says, you don't have an architecture yet.

The bridge is the two-way door: make decisions reversible wherever possible, so taking one step back to go three forward is cheap. He also wants SREs and product owners in design reviews, not only coders and architects, since SREs know how services actually run in production.

## Is code really the only deliverable?

No, and this is the section most teams should steal. Service code is the easy part: a dedicated team writes it and it gets engineers promoted. Monitoring, alerting, runbooks, customer documentation, security testing, deployment tools, SLAs, OLAs and SLOs, admin tools and reporting are deliverables too. Put them in the backlog, since the backlog is king in most Agile shops. Consider a release sprint where non-blocking code waits while the team fixes bugs, finishes non-code collateral, runs game days that break non-production to test runbooks and incident response, rehearses deployments and trains operations staff. And reward the engineers who do that work.

## Who should watch

Tech leads, TPMs and SREs who sit in sprint planning and keep losing the argument for reliability work. It is a principles talk with good war stories, not a tooling walkthrough.

## Related Conf42 talks

- Tanveer Gill on [graceful degradation when everything goes wrong](https://www.conf42.com/Chaos_Engineering_2023_Tanveer_Gill_graceful_degradation_everything_goes_wrong).
- Giulio Vian on [technical debt as the right metaphor](https://www.conf42.com/DevSecOps_2022_Giulio_Vian_technical_debt_right_metaphor_continuous_update).
- Matthew Schillerstrom on [feature flags for reliability and agile response](https://www.conf42.com/Chaos_Engineering_2024_Matthew_Schillerstrom_feature_flags_reliability_agile_response).

[Watch David Argent's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_David_Argent_avoid_agile_victim)

[Watch the talk on YouTube](https://youtu.be/_eWEfXOs51M).

## Watch the talk

[How to Avoid Being an Agile Victim](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_David_Argent_avoid_agile_victim) at Conf42 Site Reliability Engineering (SRE) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

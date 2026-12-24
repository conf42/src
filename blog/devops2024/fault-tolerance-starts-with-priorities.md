# Fault tolerance starts with deciding what is allowed to break

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/devops2024/fault-tolerance-starts-with-priorities

In short: Maria Rogova (Meta) at Conf42 DevOps 2024 on fault-tolerant systems - rank features first, then test your tools, degrade gracefully and add redundancy

You cannot protect everything, so the first design decision in a fault-tolerant system is which parts are allowed to fail. At Conf42 DevOps 2024, Maria Rogova, Software Engineer at Meta, walks through resilience in two halves: the system design (modularity, graceful degradation, redundancy) and the tooling and process needed to keep that design honest once it ships, because a well-designed system with poor maintenance still falls over.

It is a compact checklist talk, a good refresher or a first map of the territory rather than a war story from Meta's infrastructure.

## Do you really need fault tolerance everywhere?

She starts with the failure types: hardware, network, human error (which she notes happens quite often), environmental disasters such as floods or lightning, and security breaches. Then comes the question most teams skip. With unlimited engineers, time and money you could build the perfect system; in the real world you prioritise, and you ask whether each protection is worth it from a business perspective.

Her exercise: list every feature and rank them against each other. In a food delivery shop, a broken checkout stops the business. Broken search suggestions do not. That ranking tells you which parts to duplicate and which to leave alone.

## Test the tools you will lean on during the outage

The process half has a few points that are easy to nod along to and rarely done:

- **Monitoring with automatic detection**: thresholds, false positives and all, because nobody can watch dashboards day and night.
- **A test environment as close to production as possible**, such as a small copy of the cluster, plus stress tests for your Black Friday.
- **Test your tools.** Maria Rogova said at Conf42 DevOps 2024: "Test that your monitoring system is actually monitoring, test that your recovery script is actually working."
- **Automate recovery and write runbooks**, so that mid-incident nobody is guessing a command's parameters and a new joiner can still act.
- **Chaos engineering**, run as a controlled process you can roll back. Her example: a system spread across three data centres but designed to run on two, so disconnect one and check.
- **Incremental rollout**: ship to a small percentage of users, wait, watch metrics, expand. A critical bug then hits a few people instead of everybody.

## Ask what happens when each box goes down

On design, she wants systems modular, distributed and scalable, and then she proposes an exercise for the finished draft: go component by component and ask what happens if this one goes down. The database, this service, that process. The answer should be that the system is okay. If it is that everything goes down, you have found a single point of failure. External dependencies count too: if a third-party API starts returning errors, does your system still work?

Graceful degradation is the part she finds most interesting. Under memory pressure, return a simplified response instead of failing. And think about the UI: if the "find similar" feature behind a product button is down, decide in advance whether you grey the button out or hide it.

## Diversity and redundancy, with their costs

Diversity means more maintenance, she admits, but it protects you. If the company chat runs on the same internal infrastructure that just went down, engineers cannot coordinate the recovery, so keep a backup channel. Likewise consider a second cloud provider, not only a second data centre.

Then the redundancy catalogue: hardware (RAID, hot standby), software (process replication, and N-version programming, where a critical function is implemented several times and the outputs compared), multiple network paths, data mirroring and backups, and geographic spread across data centres or countries.

## The improbable happens

She closes with reminders that low-probability failures are not zero-probability: four successive lightning strikes on a Google data centre on 13 August 2015, and Twitter and Instagram both having problems on 14 July 2022 for unrelated reasons. Her most recent example, from January 2024, involved external APIs again: Amazon product descriptions replaced with an LLM's "I apologize but I can't fulfill this request" because sellers had automated them with ChatGPT.

## Who should watch

Engineers moving into system design or on-call ownership who want a structured checklist, and team leads who need a vocabulary for arguing that the checkout path deserves more redundancy than search. Experienced SREs will know most of it; the feature-ranking and test-your-tools points are still worth stealing.

## Related Conf42 talks

- Adrian Hornsby on [getting started with chaos engineering](https://www.conf42.com/Chaos_Engineering_2020_Adrian_Hornsby_getting_out_of_the_starting_blocks) at Conf42 Chaos Engineering 2020.
- Vilas Veeraraghavan on [resilience adoption](https://www.conf42.com/Chaos_Engineering_2020_Vilas_Veeraraghavan_resilience_adoption) at Conf42 Chaos Engineering 2020.
- Nick Hodges on [self-healing systems](https://www.conf42.com/Chaos_Engineering_2022_Nick_Hodges_self_healing_systems) at Conf42 Chaos Engineering 2022.

[Watch Maria Rogova's talk](https://www.conf42.com/DevOps_2024_Maria_Rogova_faulttolerant_systems)

[Watch the talk on YouTube](https://youtu.be/KqVoKeOPATQ).

## Watch the talk

[Architecting for Resilience: Strategies for Fault-Tolerant Systems](https://www.conf42.com/DevOps_2024_Maria_Rogova_faulttolerant_systems) at Conf42 DevOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

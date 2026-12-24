# Fail over all the time, and get paged at 2pm instead of 2am

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/ce2021/fail-over-all-the-time-salesforce

In short: Ryan Guest (Salesforce) at Conf42 Chaos Engineering 2021 on an architecture that fails over on every request, so the error path is the normal path

Failover code is the code you run least and trust most, which is a bad combination. Ryan Guest, Software Architect at Salesforce, used his [Conf42 Chaos Engineering 2021 talk](https://www.conf42.com/Chaos_Engineering_2021_Ryan_Guest_cloud_architecture_embracing_failover) to describe a reference architecture his team runs in production that removes the distinction: every request may go to any server in the pool, so failover happens all day long, and failures show up when the whole team is awake.

It's a short talk built around one idea and its trade-offs.

## Why optimise for 2pm pages?

Every seasoned engineer, Guest says, has a 2am page story, and the industry treats it as a rite of passage. He admits the firefighting feels good. But it burns people out, crowds out innovation, and organisations tend to reward the person who saves the day over the one whose system never needed saving. His premise: design so that when something breaks, you deal with it in the afternoon with full cognitive ability and the team on hand.

Some context: Guest has spent 13 years at Salesforce, mostly on the core platform in data privacy and security, and the talk comes as Salesforce finished re-architecting its infrastructure as Hyperforce, with goals such as local data storage, B2B and B2C scale, backwards compatibility and running on more than one cloud substrate.

## Where do the worst bugs hide?

The classic pattern is try server A, and if that fails, try server B. It works for simple systems, but the fallback only runs after something has already gone wrong.

Guest's favourite distributed systems paper, an analysis of production failures in distributed data-intensive systems from the University of Toronto, studied the worst bugs in open-source systems such as Cassandra and Hadoop. Most catastrophic failures could have been prevented by simple testing of error-handling code, and grepping error handlers for TODO and FIXME comments was a good way to find the trouble spots. If the error path is where the bugs are, run the error path constantly.

## What does failing over all the time look like?

"What if all the time we were just in failover mode and just operate like that?" Guest said at Conf42 Chaos Engineering 2021.

Version one is a coin flip: heads goes to server one, tails to server two. If one dies, traffic keeps flowing to the other, users notice nothing, and the logs and alerts wait for business hours. Split the two servers across cloud providers and you gain more reliability. The mindset changes too: there is no primary and no secondary, just a pool, and neither client nor server cares which path a request took. One practical addition: they sign requests, so a server that is out of date or on the wrong version can be detected.

## Isn't 50/50 naive?

Yes, so the choice of server becomes a function with probabilities that add up to one. His illustrative split sends 90% of requests to the nearest server (the speed of light still wins), 2% to a service on another cloud provider, 2% to another region and 3% to an on-premises service. The small slices are the point: every failover route gets real traffic every day, so you know it works before you need it.

## When should you not do this?

Guest is clear about the trade-offs:

- **Data that changes often.** Write-heavy workloads bring replication and consistency trouble when requests bounce around the world.
- **Chatty protocols.** Keep those close together.
- **Performance over reliability.** If a fast failure beats a slow answer, this is the wrong design.

It fits best where data is mostly stable or versioned, and where a request taking ten times as long is fine as long as it gets an answer.

## Who should watch

Architects and on-call engineers designing multi-region or multi-cloud services, especially read-heavy ones. A short talk, one idea, worth it.

## Related Conf42 talks

- Leonid Belkind on [generic mitigations for self-healing systems](https://www.conf42.com/Chaos_Engineering_2021_Leonid_Belkind_generic_mitigations_self_healing_systems) at the same event.
- Kyle Shelton on [disaster recovery preparedness](https://www.conf42.com/Chaos_Engineering_2022_Kyle_Shelton_disaster_recovery_preparedness) at Conf42 Chaos Engineering 2022.
- Tanveer Gill on [graceful degradation when everything goes wrong](https://www.conf42.com/Chaos_Engineering_2023_Tanveer_Gill_graceful_degradation_everything_goes_wrong).

[Watch Ryan Guest's talk](https://www.conf42.com/Chaos_Engineering_2021_Ryan_Guest_cloud_architecture_embracing_failover)

[Watch the talk on YouTube](https://youtu.be/gxV9dtM6FgE).

## Watch the talk

[Normalizing Chaos: A Cloud Architecture for Embracing Failover](https://www.conf42.com/Chaos_Engineering_2021_Ryan_Guest_cloud_architecture_embracing_failover) at Conf42 Chaos Engineering 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

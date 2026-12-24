# 100 ms of database delay, 500 ms for the user

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/sre2020/chaos-engineering-verifies-sre-assumptions

In short: Mikolaj Pawlikowski (Bloomberg LP) at Conf42 Site Reliability Engineering 2020 on using chaos engineering to verify SRE assumptions and SLOs

Add 100 milliseconds of latency between a blog engine and its database, and users wait about 500 more. At Conf42 Site Reliability Engineering 2020, [Mikolaj Pawlikowski](https://www.conf42.com/Site_Reliability_Engineering_2020_Mikolaj_Pawlikowski_sre_chaos_engineering), Software Engineer Project Lead at Bloomberg LP, argued that chaos engineering is how SREs check the assumptions behind their SLOs, and showed it in two short demos.

It's an introduction: definitions first, then a plug for his book, then the demos. The demos are the reason to watch.

## Is chaos engineering just breaking things in production?

No, and he spends some time on why the Chaos Monkey reputation hurts. Randomly killing VMs makes a good headline, and it also makes people say they would never do that here. His definition is more modest and more useful.

"What we're after is experimenting to verify hypothesis about our system's behavior in the presence of failure," Mikolaj Pawlikowski said at Conf42 Site Reliability Engineering 2020.

You inject failure you reasonably expect, in controlled amounts, and either confirm the system behaves as you think or learn what needs fixing. Production is the holy grail because no staging environment is a perfect copy, but it isn't the entry fee. His book, Chaos Engineering: Crash Test Your Applications (in Manning early access at the time), starts from a single process on a single machine, blocking system calls to see whether the error handling and retries you assumed are actually there. It then climbs through network failures, JVM bytecode injection, Docker, Kubernetes and front-end JavaScript.

On the SRE side he walks through SLIs, SLOs and SLAs with a meme API whose 99th percentile response time should stay between 100 and 200 milliseconds, and defines SRE as operations with software engineering used to automate the toil away.

## What does the Docker demo show?

Ghost, the blogging engine, runs on Docker Swarm next to MySQL 5.7. Apache Bench with concurrency 1 for 10 seconds gives the steady state: after a cache warm-up, about 50 milliseconds per request.

Then Pumba, an open-source tool that wraps the Linux tc traffic control utility, adds 100 milliseconds of delay to the database container's network for 120 seconds. It runs tc from a separate container attached to the target, so the database image needs no changes. Per-request time jumps to roughly 500 milliseconds, from about 200 requests in 10 seconds down to 18.

The lesson is the multiplier. Ghost talks to the database several times per page, so the delay compounds. By the same reasoning, a one-second database delay would probably cost users closer to five seconds. That's the kind of fact you want before the incident, not during it.

## What does the Kubernetes demo show?

On a single-node minikube cluster, Pawlikowski uses PowerfulSeal, a Kubernetes chaos tool he wrote. Policies are YAML scenarios of steps and checks. The first one, about twenty lines, matches pods in every namespace, filters out the running ones and asserts the count is zero: 11 pods matched, none failing. Flip the filter and it fails as expected. PowerfulSeal can fail fast or run continuously and expose metrics for scraping.

The second policy encodes a real deployment SLO: a new deployment and service must answer within 30 seconds. It applies a Goldpinger deployment (his other tool, which builds a connectivity graph between nodes), waits 30 seconds, hits the service with an HTTP probe and cleans up after itself. Run continuously, it tells you whether that 30-second promise still holds. PowerfulSeal also has drivers for AWS, Azure, OpenStack and Google Cloud for node-level actions such as stopping a master.

## Who should watch

SREs who have heard of chaos engineering but filed it under Netflix-only. Anyone with an SLO they have never tested will get an afternoon project out of it. If you already run chaos experiments, the demos will feel familiar.

## Related Conf42 talks

- Uma Mukkara on [Kubernetes resilience with Litmus](https://www.conf42.com/Site_Reliability_Engineering_2020_Uma_Mukkara_kubernetes_resilience_sre) at the same event.
- Adrian Hornsby on [getting chaos engineering out of the starting blocks](https://www.conf42.com/Chaos_Engineering_2020_Adrian_Hornsby_getting_out_of_the_starting_blocks).
- Long Zhang on [chaos engineering for the JVM](https://www.conf42.com/Chaos_Engineering_2020_Long_Zhang_jvm).

[Watch Mikolaj Pawlikowski's talk](https://www.conf42.com/Site_Reliability_Engineering_2020_Mikolaj_Pawlikowski_sre_chaos_engineering)

[Watch the talk on YouTube](https://youtu.be/9pBMn3DwHNY).

## Watch the talk

[SREs love Chaos Engineering](https://www.conf42.com/Site_Reliability_Engineering_2020_Mikolaj_Pawlikowski_sre_chaos_engineering) at Conf42 Site Reliability Engineering 2020.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

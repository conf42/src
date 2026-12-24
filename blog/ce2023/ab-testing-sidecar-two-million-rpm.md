# Gojek's A/B testing platform hit 2 million RPM by moving into a sidecar

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/ce2023/ab-testing-sidecar-two-million-rpm

In short: Riteek Srivastava (Gojek Tech) at Conf42 Chaos Engineering 2023 on scaling an A/B testing platform from 100K to 2M RPM with a sidecar

An experimentation service is one more network call in the middle of every flow it touches, so it has to be fast for everybody, including the client running two experiments next to the one running hundreds. At Conf42 Chaos Engineering 2023, Riteek Srivastava, Lead Software Engineer at Gojek Tech, tells how Litmus, Gojek's A/B testing platform, went from about 100K requests per minute in 2019 to about 2 million in 2022, and why the architecture that finally scaled was the one that pushed the work out to the clients.

## What does Litmus do?

Litmus does two things: experiments (A/B tests with two or more variants) and releases (a staggered rollout of the winning variant). His example is Gojek's driver allocation algorithm: instead of shipping a tweaked algorithm straight to production, you run old against new for a few weeks and let booking conversion decide.

The detail that shapes the whole design is targeting rules. Experiments carry rules such as an app version newer than 3.12, a platform in Android or iOS, or a latitude/longitude inside a set of circles. Every request has to evaluate the rules of every experiment a client runs, which makes the service CPU-intensive and makes response time proportional to the number of experiments. The non-functional targets were low latency, high availability, high throughput and weak (eventual) consistency.

## Why splitting reads and writes was not enough

Version one was a single Litmus server cluster on a Postgres primary, serving both the portal where experimenters edit experiments and the clients asking which variant to use. The traffic was lopsided. Srivastava said at Conf42 Chaos Engineering 2023: "The read throughput is around six to seven x larger than the write throughput." Sharing one cluster meant heavy reads could starve writes, a single deployment touched both paths, and the primary database took everything.

Version two separated write servers (portal, primary database) from read servers (clients, replica). Each side could scale and deploy on its own. Two problems remained. All clients still shared the read cluster's CPU, so a client with hundreds of experiments slowed down a client with two. And it did not scale horizontally, since every new server opened more Postgres connections until the database's maximum knocked servers over. Both architectures held up to roughly 500K throughput within the SLA.

## How fast was it growing?

Fast, and unevenly. Active experiments went from 178 to 739 to about 1.8K by the end of 2022, with about 1.6K active releases. Year-end peak throughput:

| Year end | Peak throughput |
|---|---|
| 2019 | ~100K RPM |
| 2020 | ~500K RPM |
| 2021 | ~1.1M RPM |
| 2022 | ~2M RPM |

The distribution of experiments per client was just as skewed, and so were the expectations: a heavy client might accept a 50 ms p99, a light one has no reason to.

## The sidecar: every client pays for its own rule parsing

Version three runs a Litmus sidecar next to each client process. The sidecar polls the write servers every few seconds (configurable, five in his example) for that client's experiments, stores them in BadgerDB, and does the rule parsing locally. Clients never touch the database, so the platform scales horizontally; the write servers alone hold the database connections. A client with a hundred experiments gives its sidecar more resources, a client with two gives it one core or less, and neither affects the other's response time.

In PACELC terms, the sidecar chooses availability over consistency during a network partition and consistency over latency otherwise, a choice the team made after surveying its clients. Because the platform team now ships code that runs on other teams' servers, every sidecar reports to central monitoring on New Relic and Grafana. The screenshot that closes the talk shows about 1.61 million RPM at a p99 of 9.52 ms.

## Who should watch

Engineers designing any high-read, CPU-heavy internal platform: feature flag services, config services, authorization. It is a system design story rather than a chaos engineering talk, compact, with the numbers to back each architectural step.

## Related Conf42 talks

- Bhavana Reddy Chadagonda on [A/B testing and experimentation](https://www.conf42.com/Kube_Native_2025_Bhavana_Reddy_Chadagonda_abtesting_experimentation_careers) at Conf42 Kube Native 2025.
- Travis Gosselin on [deploy velocity with feature flags](https://www.conf42.com/Site_Reliability_Engineering_2022_Travis_Gosselin_unleashing_deploy_velocity_feature_flags).
- Matthew Schillerstrom on [feature flags for reliability](https://www.conf42.com/Chaos_Engineering_2024_Matthew_Schillerstrom_feature_flags_reliability_agile_response).

[Watch Riteek Srivastava's talk](https://www.conf42.com/Chaos_Engineering_2023_Riteek_Srivastava_ab_testing_platform_at_scale)

[Watch the talk on YouTube](https://youtu.be/PqhRGgZMgn0).

## Watch the talk

[A/B testing platform at scale](https://www.conf42.com/Chaos_Engineering_2023_Riteek_Srivastava_ab_testing_platform_at_scale) at Conf42 Chaos Engineering 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

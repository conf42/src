# Six replicas, min ISR three: breaking a multi-region Kafka on purpose

Conf42 Blog, 2026-12-03. https://www.conf42.com/blog/chaos2026/kafka-region-failure-break-it

In short: Harini Rajendran (Citadel) at Conf42 Chaos Engineering 2026 on proving a three-region Kafka survives losing a region, with six failure tests and a WAN surprise.

A Kafka cluster spread over three regions is not automatically a Tier Zero system. It becomes one when you have lost a region on purpose and watched what the producers did. At Conf42 Chaos Engineering 2026, Harini Rajendran, a tech lead at Citadel who runs messaging infrastructure there, walks through the configuration that lets Kafka keep serving through a regional outage, plus the six tests that prove it.

Her goal is stated plainly: keep the cluster serving traffic as normally as possible when an entire region goes down, and still be able to roll brokers one at a time, because "break glass maintenance cannot always wait for an outage to end."

## Why replication factor six and min ISR three?

The layout is three isolated regions with two brokers each, every broker given a rack value for its region so replicas spread across failure domains. With a replication factor of six, each region holds two replicas of every partition. Lose region C and four replicas survive in A and B.

The trick is the minimum in-sync replicas, set to three. A rolling restart of the survivors drops the ISR from four to three and back, which still satisfies the minimum, so writes continue during patching of a degraded cluster. The limit is deliberate: lose a region plus two more brokers and you are down to two replicas, below the minimum, and Kafka rejects writes rather than weaken durability. Her design tolerates a regional outage plus one more broker failure or restart, not unlimited failures.

Producers have to cooperate: Tier Zero writers use `acks=all`, which waits for the in-sync replicas that exist, not for all six. Her point is that broker config, topic config and client config are three layers, and removing any one breaks the guarantee.

## How many controllers do you need?

The KRaft controller quorum gets its own answer. With a static quorum you need three controllers per region, nine in total, so a lost region still leaves six and a majority of five. On Kafka 3.9 or later with dynamic quorums, five controllers (two, two and one) are enough, at the price of a manual step: after the region drops you remove the two unavailable voters, leaving three voters and a majority of two, which still lets you roll controllers one at a time.

## What did the six tests show?

1. **Region down.** Shut down every broker in one region, then roll the survivors. Producers keep getting acks, ISR stays at three or more, and a test suite checks that every acknowledged write can be read back. A brief spike in client errors during leader moves is expected.
2. **Region isolation.** Firewall rules cut region C off from A and B. Clients in A and B carry on after some leader elections; a client that can only reach region C cannot read or write, which is the intended behaviour.
3. **Producer acks.** Take brokers down one by one: writes succeed with six, four and three replicas, and fail with two. The test also checks your clients are configured to fail cleanly.
4. **Controller quorum.** The manual voter removal, then a rolling restart of the remaining controllers.
5. **WAN degradation.** Add latency, then packet loss between regions, until replicas fall out of the ISR.
6. **Recovery.** Compare a returning region with and without replication throttling.

Two results stand out. On the WAN test, she reports: "The biggest takeaway for me was that degraded WAN can be much, much more dangerous than a completely unavailable one." Clients suffer under a half-working link, and cutting the affected region completely triggered leader elections after which client latency went back to normal. That became part of their disaster recovery policy: if the cluster can tolerate losing a region, isolating it may beat limping along.

On recovery, an unthrottled catch-up puts CPU, disk IO and network egress pressure on the surviving regions and hurts client latency; throttling protects live traffic at the cost of a slower recovery. Planning for failure, she says, is not enough: plan the return too.

## Who should watch

Anyone who runs Kafka and has a slide that says multi-region but no test that backs it. The talk is practical about config values and test design; it does not claim numbers beyond them. Skip it if you want a Kafka 101, since it assumes you know ISR, acks and KRaft.

Her closing line is worth stealing for the runbook: "Don't just hope it survives. Break it and know it." The team repeats these tests after architecture, config, infrastructure or traffic changes, and runs DR drills every few months.

## Related talks at Conf42 Chaos Engineering 2026

- [Amit Singh Negi (T-Mobile) on autoscaling a stateful service through a flash crowd](https://www.conf42.com/Chaos_Engineering_2026_Amit_Singh_Negi_autoscaling_crowd_brain), another case of protecting state while capacity moves.
- [Praveen Kumar Gopalakrishnan (Salesforce) on rebuilding API trust after a breach](https://www.conf42.com/Chaos_Engineering_2026_Praveen_Kumar_Gopalakrishnan_backup_api_recovery), on why a backup is not yet a recovery.
- [Pavel Konnikov (Novacard) on chaos engineering for metro-wide and regional data center loss](https://www.conf42.com/Chaos_Engineering_2026_Pavel_Konnikov_metro_center_regional), the same question from the data center side.

[Watch Harini Rajendran's talk](https://www.conf42.com/Chaos_Engineering_2026_Harini_Rajendran_kafka_region_chaos), part of [Conf42 Chaos Engineering 2026](https://www.conf42.com/chaos2026).

[Watch the talk on YouTube](https://youtu.be/un5puI2fWv8).

## Watch the talk

[When a Region Fails: Chaos Engineering for Multi-Region Kafka](https://www.conf42.com/Chaos_Engineering_2026_Harini_Rajendran_kafka_region_chaos) at Conf42 Chaos Engineering 2026.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

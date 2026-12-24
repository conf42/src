# How Wix moved 2,000 services to managed Kafka without downtime

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/cloud2022/wix-kafka-migration-christmas-eve-bug

In short: Natan Silnitsky (Wix) at Conf42 Cloud Native 2022 on a live, automated, reversible migration to multi-cluster Confluent Cloud

Wix moved the Kafka traffic of 2,000 microservices from self-hosted, one-cluster-per-data-center Kafka to a multi-cluster Confluent Cloud setup with traffic flowing the whole time. At Conf42 Cloud Native 2022, Natan Silnitsky, a backend infrastructure team lead at Wix, explained how a replicator with offset mapping, an orchestrator and their own client layer kept it lossless, and how a Kafka bug on Christmas Eve 2021 started deleting records.

Silnitsky said at Conf42 Cloud Native 2022: "This was the most challenging project I have ever led."

## Why leave self-hosted Kafka?

Growth. Per cluster, Wix went from around 5,000 topics and a little under half a billion messages a day in 2019 to more than 20,000 topics and over 2.5 billion messages a day. The metadata load made broker restarts slow enough to hurt production. The plan: split into more, smaller clusters per data center, grouped by SLA to shrink the blast radius, and let Confluent Cloud handle broker balancing, version upgrades, capacity changes and tiered storage for long retention.

Developers pick a cluster by adding a logical cluster name to their producer or consumer spec, and a back office shows which cluster a topic lives on.

## Greyhound was the lever

Wix doesn't use the Kafka client directly. Greyhound, its open source layer on top of the Kafka SDK, is a library for JVM services in Scala and Java and a sidecar-style service for Node, Go and Python. Because every service talks to Kafka through it, the migration team could tell Greyhound, from outside the service, to unsubscribe from one cluster and subscribe to another. No code change, no redeploy.

## How do you switch consumers without losing a message?

The first plan was to drain a whole data center and switch with no traffic. It was dropped: some services relied on a single data center, and flipping everything at once was neither gradual nor easy to roll back. So they migrated live.

- A **replicator service** consumes each partition from the self-hosted cluster, produces to the matching partition in Confluent Cloud, and records an offset mapping (offset 57 in the old cluster maps to, say, offset 5 in the new one).
- A **migration orchestrator** asks the replicator to copy all topics for a consumer group, waits for zero lag, then asks Greyhound to unsubscribe from the old cluster.
- Once no pod is subscribed to the old cluster, it tells Greyhound to subscribe to Confluent Cloud from the mapped offsets: no lost messages, no duplicate processing.
- Producers come later and are simpler: flip the state and restart.

The scripts check state themselves but deliberately don't self-heal. On anything unexpected they stop and alert the person running them, who has a ready-made rollback. Practise the whole forward-and-back dance on test topics first, fed with relayed real production traffic, and build a dedicated dashboard that shows only what the migration operator needs.

## The Christmas Eve bug

Producers can only move once all of a topic's consumers have, so the replicator kept picking up more topics, and its single consumer group grew huge. Replication stopped with a sync group error: the maximum message size between the group and the broker was too small for that many partitions. They raised message.max.bytes dynamically from 1 MB, and it worked.

On Christmas Eve 2021 the same error came back, and they bumped it again, from 4 MB to 8 MB. Then records started vanishing far faster than retention allowed, including from compacted topics that were the source of truth for some data. The cause was a bug in certain Kafka versions. Silnitsky said at Conf42 Cloud Native 2022: "if you change these configuration dynamically twice, it reverts the log configuration to be the default." Every topic's cleanup policy and retention fell back to cluster defaults.

They got lucky: the change hadn't been made in every data center, so records were restored from another one. The fix was a dummy per-topic config change on every topic, then a rule of no more dynamic config changes; instead the replicator was split into several consumer group shards, each owning a set of topics.

## What they kept afterwards

The migration plumbing became a feature. Greyhound can now be told externally to switch a consumer's cluster, skip corrupted messages, or throttle processing rate per pod to protect a struggling database.

## Who should watch

Anyone planning a Kafka cluster migration, self-hosted to managed or just splitting a cluster. The offset mapping and the rollback discipline transfer directly; the Christmas Eve story is a reason to check your broker version before touching dynamic configs.

## Related Conf42 talks

- Bogdan Sucaciu on [event-driven architectures with Apache Kafka](https://www.conf42.com/Enterprise_Software_2021_Bogdan_Sucaciu_event_driven_architectures_apache_kafka) at Conf42 Enterprise Software 2021.
- Lorna Mitchell on [going big with Apache Kafka and open source](https://www.conf42.com/Golang_2021_Lorna_Mitchell_go_big_apache_kafka_open_source) at Conf42 Golang 2021.
- Muralidhar Basani on [simplifying Kafka governance](https://www.conf42.com/DevSecOps_2023_Muralidhar_Basani_simplifying_kafka_governance) at Conf42 DevSecOps 2023.

[Watch Natan Silnitsky's talk](https://www.conf42.com/Cloud_Native_2022_Natan_Silnitsky_migrating_multi_cluster_managed_kafka_0_downtime)

[Watch the talk on YouTube](https://youtu.be/nELuSb_MsYY).

## Watch the talk

[Migrating to Multi Cluster Managed Kafka with 0 Downtime](https://www.conf42.com/Cloud_Native_2022_Natan_Silnitsky_migrating_multi_cluster_managed_kafka_0_downtime) at Conf42 Cloud Native 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

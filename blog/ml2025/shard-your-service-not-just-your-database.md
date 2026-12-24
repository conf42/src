# Shard the service, not just the database

Conf42 Blog, 2026-11-29. https://www.conf42.com/blog/ml2025/shard-your-service-not-just-your-database

In short: Salesforce engineer Rahul Singh Thakur at Conf42 Machine Learning 2025 on sharding service instances for high availability and fault isolation.

Replicas protect you from a dead pod, not from a bad deploy or a broken availability zone that takes every replica with it. At Conf42 Machine Learning 2025, Rahul Singh Thakur, Lead Member of Technical Staff at Salesforce, proposed taking sharding up a level: run several independent instances of the whole service, give each a slice of customers, and route every request consistently to its shard.

It's a short architecture talk without slides full of numbers, and it's more practical than most because he spends half of it on what gets harder.

## One instance is one blast radius

His starting point: without sharding, everything flows to one place. That's a single point of failure, there's no room for intelligent load distribution, and any problem hits all incoming traffic at once. With, say, five shards each serving 20% of customers, losing one instance costs 20% of capacity rather than all of it.

## The metadata service does the routing

The key new component is a metadata service. Its job is consistent routing: identify a request (by IP address or customer credentials) and always send it to the same shard. It also knows which shards exist and holds metadata about the services taking part. Around it sit two more pieces: a provisioning service that spins shard instances up or down as the product grows or shrinks, and a configuration service, because shards of the same service may need different runtime properties.

## What you get for the trouble

Thakur's benefit list goes beyond availability:

- **Better caching**: each shard sees the same customers repeatedly, so a local cache is far more effective.
- **Safer deployments**: release to one shard first, validate, then roll on, so a regression hits a fraction of customers.
- **Targeted scaling**: if one shard serves current-day data and others serve historical data, scale the hot one independently.
- **Fault isolation**: put shards in different availability zones and an AZ outage takes out one shard, not the service.
- **Cost flexibility**: scale shards up and down at different times instead of keeping one giant instance at peak size.

## What gets harder

This is the part worth the watch. Debugging gets more complex because you first have to know which shard a customer lives on and what configuration it runs. Infrastructure complexity grows with the provisioning layer. Moving customers between shards is the biggest challenge, especially for stateful services, and live data migration brings consistency and latency risk.

His mitigations are concrete. For moves, use dual ingestion: keep writing to the old shard, start writing to the new one, switch reads once they're in sync, then clean up, ideally with retention-based cleanup so old data ages out on its own. Customers shouldn't notice the switch. For routing latency, cache the shard map in the metadata service, since adding or removing shards is rare, and invalidate on change. For debugging, give every shard proper dashboards and alarms and make the customer-to-shard mapping visible.

## Who should watch

Backend and platform engineers whose replicated service still fails as one unit, and SREs looking for a cell-style architecture explained without a vendor attached. Note that despite the conference track there's no machine learning in it; it's a distributed-systems talk.

## Related Conf42 talks

- Rahul Singh Thakur again on [Kube-native sharding across zones](https://www.conf42.com/Kube_Native_2025_Rahul_Singh_Thakur_sharding_uptime_architecture), from Conf42 Kube Native 2025.
- Andrew Robinson on [fault isolation with shuffle sharding](https://www.conf42.com/Site_Reliability_Engineering_2021_Andrew_Robinson_fault_isolation_shuffle_sharding).
- Karthickram Vailraj on [database sharding and replication for fintech platforms](https://www.conf42.com/Platform_Engineering_2025_Karthickram_Vailraj_sharding_replication_database).

[Watch Rahul Singh Thakur's talk](https://www.conf42.com/Machine_Learning_2025_Rahul_Singh_Thakur_sharding_availability_scalability)

[Watch the talk on YouTube](https://youtu.be/2OjKr2LJDqg).

## Watch the talk

[Enhancing Cloud Scalability and Fault Tolerance: Sharding Strategies for High Availability](https://www.conf42.com/Machine_Learning_2025_Rahul_Singh_Thakur_sharding_availability_scalability) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

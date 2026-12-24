# Put Kafka between your OpenTelemetry collectors and scale on lag

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/sre2024/kafka-buffer-for-opentelemetry-collectors

In short: Pranay Prateek (SigNoz) at Conf42 SRE 2024 on putting Kafka between OpenTelemetry collectors so ingestion spikes queue up instead of dropping data

An OpenTelemetry Collector that receives a 10x traffic spike has two options: scale up in time or drop data. At Conf42 SRE 2024, Pranay Prateek, co-founder of SigNoz, explained how SigNoz Cloud stopped betting on the first option by putting Kafka between its gateway collectors and each tenant's collector, then scaling the tenants on consumer lag.

It is a production architecture walkthrough from people who run an observability backend for paying customers, which makes it more useful than the usual forum thread on whether to use Kafka with OpenTelemetry at all.

## What is wrong with collectors talking straight to collectors?

Prateek recaps the OpenTelemetry Collector as a pipeline of receivers (more than 90 of them, from host metrics to Kafka), processors (attribute changes, filtering) and exporters (ClickHouse, Kafka, a vendor backend). SigNoz, an open source observability platform with 17K+ GitHub stars, has been OpenTelemetry-native since it started in 2021.

In the original single-tenant design of SigNoz Cloud, a load balancer sent each customer's data straight to that tenant's collector. Two failure modes followed. If the tenant or its database went down, agents got 5xx responses and data was lost after a few minutes. And if a customer's ingestion jumped 10x within minutes, the tenant could not scale fast enough and rejected data until its database caught up.

## Kafka as a six-hour shock absorber

The fix: customers hit a fleet of gateway collectors, which use the Kafka exporter to write into Kafka; each tenant's collector reads with the Kafka receiver. A spike lands in the queue, and the tenant keeps consuming at its own pace while it scales. The setup he showed has a 6-hour retention period, a replication factor of 3 and a 10 MB maximum message size.

There is a bonus he clearly enjoys. Collectors are stateless and horizontally scaled, so the spans of one trace can land on different instances, which makes tail-based sampling awkward. With Kafka you can use the trace ID as the partition key, so all spans of a trace go to one partition and the sampling decision gets easy. Dropping every health-check trace becomes a filter, not a distributed systems problem.

## Consumer lag is the scaling signal

SigNoz monitors SigNoz with SigNoz (the monitor monitoring itself): records produced and consumed per tenant, producer-to-consumer latency, and consumer lag. Pranay Prateek said at Conf42 SRE 2024 that "consumer lag is like one of the pointers which helps you decide what to and when to scale the tenants". When lag on a partition crosses a threshold, they get alerted and scripts add consumers. The ceiling is partition count, since partitions are Kafka's unit of parallelism, so more tenant collectors also means more partitions.

Batching pays off too: because collectors send data in batches, they see a compression factor of 10 to 15 before it enters Kafka.

## What is still unfinished?

He is candid about the gaps. Partitions are not yet added automatically as a topic's ingestion grows. A tenant collector that hits a permanent failure can leave a partition stuck; the plan is to drop after a few retries or send the message to a dead letter queue. They want the tenant pipeline (Kafka receiver, processors, exporter) to be synchronous, so offsets are committed only after the write to the database succeeds. And exactly-once delivery across the whole write path stays on the wish list, which anyone who has tried it will recognise.

## Who should watch

Teams running OpenTelemetry Collectors at a scale where a single customer can flood a pipeline, and anyone designing a multi-tenant telemetry backend. A short talk with a real configuration.

## Related Conf42 talks

- Dave McAllister on [OpenTelemetry for production apps](https://www.conf42.com/Site_Reliability_Engineering_2022_Dave_McAllister_opentelemetry_production_apps) at Conf42 SRE 2022.
- Nicolas Frankel on [tracing with OpenTelemetry](https://www.conf42.com/DevOps_2023_Nicolas_Frankel_opentelemetry_tracing) at Conf42 DevOps 2023.
- Natan Silnitsky on [migrating to multi-cluster managed Kafka with zero downtime](https://www.conf42.com/Cloud_Native_2022_Natan_Silnitsky_migrating_multi_cluster_managed_kafka_0_downtime) at Conf42 Cloud Native 2022.

[Watch Pranay Prateek's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Pranay_Prateek_scaling_opentelemetry_kafka)

[Watch the talk on YouTube](https://youtu.be/2DeKVSMtRvQ).

## Watch the talk

[Scaling Opentelemetry Collectors using Kafka](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Pranay_Prateek_scaling_opentelemetry_kafka) at Conf42 Site Reliability Engineering (SRE) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

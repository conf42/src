# Where Spark bills hide on Databricks and AWS EMR

Conf42 Blog, 2026-12-05. https://www.conf42.com/blog/cloud2025/spark-cost-hides-in-disks-and-autoscaling

In short: Comcast's Seshendranath Balla Venkata at Conf42 Cloud Native 2025 on cutting Databricks and AWS EMR costs via EBS, autoscaling, instance choice and shuffles.

The expensive line on a Spark bill is often not the compute you asked for but the disks, config calls and idle clusters you didn't notice. At Conf42 Cloud Native 2025, Seshendranath Balla Venkata, Senior Manager of Data Engineering at Comcast, shared how his team saved millions in operating costs on Databricks and AWS EMR, and most of the levers are settings you can check this afternoon.

## Check the disks you're already paying for

His first Databricks lever is EBS. When Spark spills or shuffles to disk, it uses the node's local storage, or EBS if there isn't any. Many instance types already ship with plenty of local disk; his example is the i3.4xlarge, with 3.6 TB of local storage. Teams still provision EBS volumes on top and pay storage, IO, snapshot and transfer costs for disks the job doesn't need. Each job's share looks small; across a large fleet it isn't. He puts the possible savings on that line at 50 to 80%.

## Autoscaling is not free

The second lever is counterintuitive for anyone raised to turn autoscaling on by default. Every upscale and downscale on Databricks calls out to AWS to change resources, and those calls cost money, repeatedly. If you know a job's history and its data volume is predictable, Seshendranath's advice is to keep the cluster static and simple, and save autoscaling for workloads that genuinely fluctuate. He cites savings of up to 28% from getting this right.

Instance choice comes next. M-family versus I-family nodes (M5.4xlarge versus i3.4xlarge in his example) have very different storage and cost profiles, and picking one because a template said so leaves money on the table. Then spot versus on-demand by SLA: high-SLA jobs on demand, lower-SLA jobs that can safely restart on spot, where an occasional reclaim costs less than the discount saves.

## Spark tuning is cost tuning

The engineering section will feel familiar to anyone who has stared at the Spark UI. Keep shuffle and disk IO minimal. Set shuffle partitions in proportion to your cores so aggregations, joins and `reduceByKey` spread across the cluster. Cache only where it stops Spark recomputing an expensive part of the DAG, not everywhere. And deal with keys that pile all the data onto one node: split the problem keys out, or salt them so the work distributes. Every one of these shortens runtime, and on a pay-per-minute cluster, runtime is the bill.

He adds lifecycle policies for datasets and alerts on job cost thresholds, so a job that suddenly runs long gets investigated instead of quietly renewed every night.

## Three flavours of EMR

On the AWS side, he compares EMR on EC2 (most control, most cluster management toil), EMR on EKS (complex to set up but scales well once running) and EMR Serverless (least control, fully automated scaling, pay for what you use). His team migrated workloads toward EMR Serverless because that's where they saw the biggest savings, and he recommends trying it, especially combined with Graviton instances, which he credits with about 20% lower cost.

The rest of the EMR list mirrors Databricks: right-size clusters to workload patterns, be stingy with autoscaling, tune Spark executors and parallelism, vacuum ACID table formats so versions don't pile up in S3, set retention on S3 objects, and automate cluster shutdowns. That last one sounds obvious until you find a cluster that has been up for weeks with nothing running on it. He has, which is why it's on the list.

## Who should watch

Data engineers and platform owners responsible for Spark spend, and FinOps folks who need to know which questions to ask a data team. It's a practitioner's checklist, not a vendor pitch, and it applies whether you run Databricks, EMR or both.

## Related Conf42 talks

- [Marcin Szymaniuk on Apache Spark SQL](https://www.conf42.com/Machine_Learning_2024_Marcin_Szymaniuk_apache_spark_sql), for the query-level side of making Spark cheaper.
- [Sruthi Erra Hareram on Databricks analytics reliability](https://www.conf42.com/Incident_Management_2025_Sruthi_Erra_Hareram_databricks_analytics_reliability), keeping the same platform dependable.
- [Pradeep Gaddamidi on cloud cost monitoring](https://www.conf42.com/DevOps_2025_Pradeep_Gaddamidi_cloud_cost_monitoring), the alerting half of his advice.

[Watch Seshendranath Balla Venkata's talk](https://www.conf42.com/Cloud_Native_2025_Seshendranath_Balla_Venkata_cost_cloud_efficiency)

[Watch the talk on YouTube](https://youtu.be/q_m12JzrYOQ).

## Watch the talk

[Cloud Compute Cost Showdown: How We Saved Millions Optimizing AWS EMR, Databricks workloads](https://www.conf42.com/Cloud_Native_2025_Seshendranath_Balla_Venkata_cost_cloud_efficiency) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

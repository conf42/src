# 950 million events a day through Kinesis without hot shards

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/cloud2024/kinesis-hot-shards-and-canary-events

In short: Akshay Jain (Innovate UK) at Conf42 Cloud Native 2024 on running a 950M-events-a-day Kinesis pipeline, shard distribution, big records and canary events

A streaming pipeline that copes with the average day is easy. The hard part is the hour a batch job rewrites half your DynamoDB table. At Conf42 Cloud Native 2024, Akshay Jain, Data Engineering Manager at Innovate UK, shares what his team learned pushing 950 million added or updated events a day from DynamoDB Streams through AWS Lambda into Amazon Kinesis, and the lessons boil down to this: spread records evenly across shards, keep records small, agree the schema first, and send fake events through the pipe to prove it works.

## What did the pipeline look like?

The upstream system was DynamoDB, updated both by APIs and by batch jobs. An ECS cluster ran a KCL application that read the DynamoDB stream and wrote to SQS. A Lambda function picked up the SQS messages, enriched them according to the data contract agreed with consumers, and wrote them to a Kinesis stream. Downstream, consumers stored the data in Elasticsearch and showed metrics in a web app. The goal: data visible in the web app as soon as possible after it landed in DynamoDB.

The tricky bit was the shape of the load, not just its size. API updates trickle in; batch jobs arrive as a flood, and the system had to absorb both.

## How many shards, and how fast can you write to them?

Kinesis makes you pick shard counts, on demand or provisioned. Akshay warns that on-demand capacity at this scale gets costly, and that provisioned capacity needs care too. On the producer side, the Lambda has to write fast enough to keep latency down but not so fast that it hits shard throttling. The team started at around 200 shards and tuned the Lambda concurrency against that.

His practical lever for the throttling side: Lambda's concurrent execution setting. Capping concurrency slows writes to the shards, which buys you time while you work out the right shard count.

## Are your shards actually evenly loaded?

Uneven partition keys give you hot shards drowning in records next to cold ones doing nothing, and you pay for both. To see it, turn on shard-level metrics with the EnableEnhancedMonitoring API (IncomingBytes, IncomingRecords, WriteProvisionedThroughputExceeded, IteratorAgeMilliseconds and friends). They cost extra. The free alternatives are counting per-shard records in the consumer, or logging the PutRecord responses, which tell you which shard each record landed in. Akshay's advice is to start with the built-in metrics.

If the distribution is skewed, he shows two fixes:

- **Hashed partition keys**: pass a hash of the record, or of a random number, as the partition key so records spread uniformly.
- **Explicit hash keys**: list the stream's shards and their hash key ranges, then assign an ExplicitHashKey to each record in round robin. When both are set, the explicit hash key wins over the partition key.

## What happens when the schema keeps growing?

The data contract kept gaining descriptive columns, comments and descriptions mostly, and every one made records bigger. A shard takes up to 1 MB per second of writes, so fatter records mean either more shards or more throttling. The fixes: compress records (GZIP, Snappy, LZ4) or use a compact format like Avro, at the price of extra CPU on both ends. The better fix, which he admits his team did not get to implement, is to keep bulky descriptive data in S3 or a database and pass a reference through the stream instead.

Which leads to his strongest opinion. Akshay Jain said at Conf42 Cloud Native 2024: "So what I generally recommend is to go for the schema registry first before even implementing streaming solutions." On AWS that means the AWS Glue Schema Registry, with versioning so producers and consumers can follow the schema as it changes. Without a registry, a shared code base holding the schema definitions does the job.

## Canary events: test the pipe with fake parcels

The best idea of the talk is the validation trick. The team published dummy events into the stream that walked through the same lifecycle as real products (open, in review, in progress, closed), recording CloudWatch metrics for each on the producer side. Consumers read the same dummy events and published their own metrics. Comparing the two on a schedule, with an acceptable deviation range, told them whether the pipeline was lagging, overloaded or broken, and alerts fired when the gap grew too wide. It's a canary for data: a cheap way to know the pipe is flowing before a user notices the dashboard is stale.

## Who should watch

Data engineers running Kinesis, or about to, especially anyone whose load arrives in batch-shaped spikes. It is a focused, AWS-specific experience report, light on theory and heavy on knobs.

## Related Conf42 talks

- Ankit Virmani on [designing streaming data pipelines](https://www.conf42.com/Cloud_Native_2024_Ankit_Virmani_streaming_data_pipelines), at the same event.
- Natan Silnitsky on [migrating multi-cluster managed Kafka with zero downtime](https://www.conf42.com/Cloud_Native_2022_Natan_Silnitsky_migrating_multi_cluster_managed_kafka_0_downtime).
- Tim Spann on [modern data streaming apps](https://www.conf42.com/DevOps_2023_Tim_Spann_modern_data_streaming_apps) at Conf42 DevOps 2023.

[Watch Akshay Jain's talk](https://www.conf42.com/Cloud_Native_2024_Akshay_Jain_aws_streaming_pipeline)

[Watch the talk on YouTube](https://youtu.be/2SkwBnChnhA).

## Watch the talk

[Best practices to manage AWS streaming data pipeline at scale](https://www.conf42.com/Cloud_Native_2024_Akshay_Jain_aws_streaming_pipeline) at Conf42 Cloud Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

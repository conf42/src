# Clickstream to dashboard in five minutes, with one Lambda as the only code

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/sre2021/clickstream-analytics-aws-kinesis-quicksight

In short: Shubhankar Sumar (AWS) at Conf42 Site Reliability Engineering 2021 on near real-time ecommerce clickstream analytics with Kinesis, Glue and QuickSight

Analytics is usually the feature a team gets to after the budget has gone. At Conf42 Site Reliability Engineering 2021, Shubhankar Sumar, Senior Solutions Architect at AWS, shows a near real-time clickstream pipeline for an ecommerce site built almost entirely from managed AWS services: CloudFront real-time logs into Kinesis Data Streams, Kinesis Data Firehose with one Lambda transform into S3, AWS Glue to catalogue it, and Amazon QuickSight via Athena on top. A click shows up on a dashboard in about five minutes.

He is careful with the word: near real time, not real time. That honesty is the most useful framing in the talk, because it tells you which half of the problem this architecture solves.

## Why does freshness matter?

His case study is Epic Games and Fortnite, a free-to-play game whose revenue depends on keeping players engaged, which in turn needs an up-to-the-minute view of player satisfaction. He cites more than 125 million players in under a year and a data lake on Amazon S3 holding over 14 petabytes and growing about 2 petabytes a month. Shubhankar Sumar said at Conf42 Site Reliability Engineering 2021: "So the value of data diminishes over time."

He maps use cases to latency budgets: messaging between microservices and in-app notifications need milliseconds, IoT ingestion and change data capture tolerate seconds, and classic ETL into a data lake can live with minutes to days. Streams are increasingly replacing message queues as the event backbone between services, because the same stream later feeds analytics.

## What does a streaming system have to guarantee?

Three requirements: data produced, captured and processed in milliseconds; a system that scales with ingestion and lets you build applications directly on the collected data rather than chaining feeds (each hop adds latency); and ordering, so the application can tell the story of what happened, and when, relative to everything else. Ingestion, processing and analytics should be decoupled so that processing never stalls the stream.

On the AWS side, the Kinesis family covers it: Data Streams to collect and store (retention configurable up to 365 days, so streams can be replayed), Data Firehose to load into S3, Redshift, Elasticsearch or Splunk with optional serverless transforms, batching, compression and encryption, Data Analytics for SQL and Java applications, Kinesis Video Streams, and Amazon MSK for teams who prefer Kafka. He quotes Data Streams making data available to S3 or Lambda within about 70 milliseconds of collection.

## How is the demo wired?

The site is a single page in an S3 bucket behind CloudFront with AWS WAF in front, listing products with Buy and View details buttons. The steps:

- **Kinesis Data Streams** sized by average record size and records per second, which determines the shard count.
- **CloudFront real-time log configuration** with a sampling rate (he uses 100%), the request fields to capture (the URI query parameters matter most, plus country, port, IP), and the stream as the endpoint.
- **Kinesis Data Firehose** consumes the stream, invokes a Lambda per record to extract product ID, name and status, and writes to S3 under year, month, day and hour prefixes, with a separate bucket for processing errors.
- **AWS Glue** workflow with a crawler builds a database and a partitioned table from those prefixes, rerun on a schedule as new data lands.
- **QuickSight** reads through Athena rather than straight from S3, so the dataset can join other sources, and shows clicks by day, hour and product.

Where do the five minutes go? Firehose buffers for at least a minute before delivering, the crawler run adds a few more, and the dashboard refresh the rest. Shubhankar Sumar said at Conf42 Site Reliability Engineering 2021: "So if you see the entire end to end architecture, there was no coding involved, only the lambda was used just to manipulate the click stream". He sketches one extension for that Lambda: count clicks without purchases on a high-value product in DynamoDB and send an SNS alert past a threshold.

## Who should watch

Teams that want product analytics without standing up a streaming platform, and engineers new to the Kinesis family who want to see how the managed pieces connect. It is an AWS architect showing AWS services, and the demo is deliberately small, so treat it as a reference architecture rather than a production design for scale or cost.

## Related Conf42 talks

- Mark Needham on [a real-time analytics dashboard with Streamlit, Apache Pinot and Kafka](https://www.conf42.com/Python_2022_Mark_Needham_realtime_analytics_dashboard_streamlit_apache_pinot_apache_kafka) at Conf42 Python 2022.
- Sagar Sudhir Behere on [streaming real-time analytics](https://www.conf42.com/Machine_Learning_2026_Sagar_Sudhir_Behere_streaming_realtime_analytics).
- Ozioma Uzoegwu on [observability for serverless applications](https://www.conf42.com/Site_Reliability_Engineering_2021_Ozioma_Uzoegwu_observability_serverless_application) at the same event.

[Watch Shubhankar Sumar's talk](https://www.conf42.com/Site_Reliability_Engineering_2021_Shubhankar_Sumar_ecommerce_data_analytics_solution_no_coding)

[Watch the talk on YouTube](https://youtu.be/rkfcYDwK_bs).

## Watch the talk

[Building Near Real-time Fully Managed Analytics Solution with Minimum to No Coding on AWS](https://www.conf42.com/Site_Reliability_Engineering_2021_Shubhankar_Sumar_ecommerce_data_analytics_solution_no_coding) at Conf42 Site Reliability Engineering 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

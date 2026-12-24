# A real-time analytics pipeline in five stages, from click to cart

Conf42 Blog, 2026-12-07. https://www.conf42.com/blog/devops2025/real-time-analytics-pipeline-five-stages

In short: Amarnath Immadisetty of Lowe's at Conf42 DevOps 2025 lays out collection, processing, storage, delivery and monitoring for real-time analytics.

Buy a washer online and the next recommendation should be a dryer, not something random from the garden aisle. Amarnath Immadisetty, a senior manager of software engineering at Lowe's, uses that example at Conf42 DevOps 2025 to frame a talk about building real-time analytics pipelines that respond within milliseconds. He splits the pipeline into five stages and names the tools that usually fill each one.

Scope check: this is an architecture overview built on public examples from Amazon, Netflix and Uber, not a tour of Lowe's internal systems. If you want a map of the moving parts and their usual tools, it delivers that.

## Collection is continuous, not a batch job

The first stage is collecting events from wherever they happen: websites (views, clicks, form submits), mobile apps, IoT devices, server and application logs, social media, and payment systems. Amarnath stresses that real-time means acting as each event arrives, via APIs, event trackers or streaming frameworks. He also points out that which sources matter depends on the business. A retailer cares about social sentiment and competitor sales; a healthcare system cares less about some of those.

One detail worth keeping: users move between the mobile app and the website, so the session has to follow them. Search on the app, see the recommendation on the web.

## Processing turns raw events into something you can act on

Processing is where events get cleaned, deduplicated, transformed and analysed. His examples are practical: the same purchase arriving from two sources should be kept once, and raw clickstream should become something like the most-clicked product in the last ten minutes. For tools he names Apache Flink and Apache Spark for open-source streaming, AWS Lambda for small tasks on new data, and Google Dataflow. He says he has seen Flink and Spark handle use cases above a million records per second without trouble.

He also makes a point teams forget: real-time decisions need history. Forecasting tomorrow's revenue or spotting a fraud pattern depends on a continuous record of past behaviour, so day one of a new pipeline will not be very smart.

## Pick storage by access pattern

The storage section sorts options into four groups. In-memory stores (Redis, Memcached) for instant recommendation lookups. NoSQL (MongoDB, Cassandra, DynamoDB) for high-scale reads and writes, with DynamoDB holding inventory so customers only see what is in stock. Time-series databases (InfluxDB, TimescaleDB, Druid) for metrics and forecasting. Data lakes (Amazon S3, HDFS) for the long history that machine learning models train on. Whatever you choose, his checklist is low latency, scalability, fault tolerance and flexible access.

## Delivery and monitoring close the loop

Delivery pushes insights to where they are used: dashboards in tools like Looker, APIs and microservices, Kafka topics, WebSockets, and alerts in Grafana that can, for example, block a suspicious card transaction. Monitoring and resilience run through every stage rather than sitting at the end.

His end-to-end example ties it together: a search event on an e-commerce site goes to a Kafka topic, Apache Flink processes it, results land in DynamoDB, the recommendation appears on screen, and Prometheus watches the whole path. He also cites industry figures for customer support sentiment analysis and return on investment; treat those as figures from articles he read rather than results from his own team.

## Who should watch

Engineers and leads starting a streaming project who want a vocabulary and a reference layout, or backend developers moving into data work. Experienced Flink operators will find it introductory.

## Related Conf42 talks

- [Real-Time Personalization at Scale: Neural Ranking Systems and Operational Breakthroughs](https://www.conf42.com/Chaos_Engineering_2025_Vedant_Agarwal_personalization_ranking_systems) by Vedant Agarwal goes further into the recommendation end.
- [Cloud-Native Analytics: Transforming Big Data into Real-Time Product Insights](https://www.conf42.com/Cloud_Native_2025_Nimit_Bhardwaj_big_data_analytics_realtime_insights) by Nimit Bhardwaj covers the analytics side in the cloud.
- [Streaming Aggregation on Cloud Scale Telemetry](https://www.conf42.com/Chaos_Engineering_2023_Shay_Lin_streaming_aggregation_cloud_scale_telemetry) by Shay Lin is a focused look at the processing stage.

[Watch Amarnath Immadisetty's talk](https://www.conf42.com/DevOps_2025_Amarnath_Immadisetty_analytics_data_customer)

[Watch the talk on YouTube](https://youtu.be/xfz47n8TrMw).

## Watch the talk

[Architecting Real-Time Analytics: Building Scalable Data Pipelines for Customer Experience Excellence](https://www.conf42.com/DevOps_2025_Amarnath_Immadisetty_analytics_data_customer) at Conf42 DevOps 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

# A reference stack for real-time customer analytics in Python

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/python2025/real-time-customer-analytics-python-stack

In short: Amarnath Immadisetty of Lowe's at Conf42 Python 2025 on Kafka, Spark or Flink, feature stores and FastAPI for real-time customer analytics, and when to skip it.

Real-time personalisation is a pipeline problem before it is a machine learning problem. At Conf42 Python 2025, [Amarnath Immadisetty](https://www.conf42.com/Python_2025_Amarnath_Immadisetty_python_analytics_realtime), Senior Manager of Software Engineering at Lowe's, laid out the layers a customer analytics engine needs, from ingestion to monitoring, with a concrete tool choice at each step and a refreshingly honest note at the end about when you do not need any of it.

## Why retailers chase milliseconds

Immadisetty opens with the customer side: a survey he cites says 82 percent of customers now expect real-time, personalised experiences. His use cases are familiar ones. Amazon-style recommendations from browsing and purchase history, card fraud flagged when you shop in an unusual state, patient vitals streamed from IoT devices, Netflix choosing what to show based on time and history, in-store offers tied to app activity, airline prices that move with search behaviour. The common shape is collect, clean, score with a pre-trained model, trigger an action, and feed the response back so the model keeps learning.

## Six layers, one tool choice each

The core of the talk is a reference architecture:

- **Ingestion**: Kafka (or Kinesis) receives events from web, mobile, IoT, payments and social. Partition by customer or event type to keep ordering where it matters, and turn on compression; he prefers Snappy for throughput.
- **Stream processing**: Spark or Flink, enriching events by joining customer profiles from Redis or DynamoDB, aggregating clicks, purchases and session length, and dropping noisy records with Python rule engines.
- **Storage**: hot data in DynamoDB or Elasticsearch, history in S3, HDFS or GCS for month-on-month comparisons; Cassandra, InfluxDB and Druid also make his list.
- **ML**: train offline on data-lake history with PyTorch, keep models in a central registry, and use a feature store such as Feast for real-time features.
- **Serving**: FastAPI, Flask or TensorFlow Serving behind REST or gRPC, with push or pull delivery depending on the consumer.
- **Monitoring**: Prometheus for Kafka consumer lag, Grafana for pipeline dashboards, the ELK stack for errors.

Nothing exotic, which is the point. Each layer is a well-trodden tool with a Python client, so one team can own the whole path.

## Performance patterns that survive load

For throughput he names Python multiprocessing or Ray for CPU-bound work, Redis caching for profiles that would otherwise hammer the database, Kafka consumer groups to absorb back pressure, and Kubernetes or Lambda autoscaling for compute. For correctness: exactly-once processing in Flink or Spark, retries, and dead-letter queues in Kafka. Sharded Redis handles low-latency lookups, and predictions that need to be fast should be served as close to the customer as possible. The dead-letter queue deserves its spot; it is where your 3am mystery events go to wait for you.

## The best slide is the one that says no

Near the end Immadisetty steps back. If a system receives ten transactions an hour, it does not need Kafka; it can write straight to a database. If the insight is not needed immediately, batch processing is fine. Understand the business use case and the data volumes first, then pick the architecture. Plenty of streaming platforms were built for a dashboard someone checks on Mondays.

He closes with business outcomes: revenue uplift from personalisation, lower churn, cheaper support. He presents those as industry ranges rather than Lowe's measurements, so take them as motivation, not a benchmark.

## Who should watch

Engineers and leads designing their first event-driven analytics platform, or inheriting one and wondering why each box exists. Teams already running Flink in production will find it a checklist rather than news.

## Related Conf42 talks

- [Building a real-time analytics dashboard with Streamlit, Apache Pinot, and Apache Kafka](https://www.conf42.com/Python_2022_Mark_Needham_realtime_analytics_dashboard_streamlit_apache_pinot_apache_kafka) by Mark Needham at Conf42 Python 2022, a hands-on Python take on the same pipeline.
- [Designing streaming data pipelines: Best Practices and Considerations](https://www.conf42.com/Cloud_Native_2024_Ankit_Virmani_streaming_data_pipelines) by Ankit Virmani at Conf42 Cloud Native 2024.
- [ML-Powered Search & Recommendation 101: From Core Concepts to Scalable Systems](https://www.conf42.com/Machine_Learning_2025_Sergey_Polyashov_recommendation_search_scalable) by Sergey Polyashov at Conf42 Machine Learning 2025.

[Watch Amarnath Immadisetty's talk](https://www.conf42.com/Python_2025_Amarnath_Immadisetty_python_analytics_realtime) or the [YouTube recording](https://youtu.be/Y0xwmXPQmow).

## Watch the talk

[Python at Scale: Building Real-Time Customer Analytics Engines for the Digital Age](https://www.conf42.com/Python_2025_Amarnath_Immadisetty_python_analytics_realtime) at Conf42 Python 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

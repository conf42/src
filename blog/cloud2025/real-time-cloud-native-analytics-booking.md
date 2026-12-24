# From batch reports to real-time product insights, in five steps

Conf42 Blog, 2026-12-05. https://www.conf42.com/blog/cloud2025/real-time-cloud-native-analytics-booking

In short: Nimit Bhardwaj of Booking.com at Conf42 Cloud Native 2025 on cloud-native real-time analytics with Kafka, Flink, data lakes and serverless compute.

A dashboard that refreshes overnight answers yesterday's question. At Conf42 Cloud Native 2025, Nimit Bhardwaj of Booking.com gave a compact introduction to cloud-native analytics: why batch-based systems leave a gap between when data is generated and when anyone can act on it, which building blocks close that gap, and a five-step path for getting there without ripping out what you have.

This is a short talk, around ten minutes, pitched as an orientation. It suits product managers and engineers who are new to streaming, or anyone who needs a clean mental model to explain why the analytics stack should change.

## The gap is the problem

Nimit's starting point is scale: he cites roughly 328 million terabytes of data generated every day. Traditional analytics systems, built around batch processing, mean decisions get made on historical rather than live data. The cost of that gap shows up as delayed decisions, missed opportunities and inefficiency. His examples of why speed matters are familiar ones: recommendations at Netflix and Spotify, banks that must act on a suspicious transaction immediately rather than hours later, and product teams tuning features from live user feedback.

## Four building blocks

He names the stack plainly:

1. **Event streaming** with Kafka or AWS Kinesis to move large volumes of live data.
2. **Serverless compute** that scales automatically, so you pay for processing only when it runs.
3. **Data lakes and warehouses** as the storage foundation for structured and unstructured data.
4. **AI and ML** on top, turning raw events into forecasts, risk signals and personalisation.

Containers and microservices make the pieces modular; streaming is what makes them real-time.

## Uber as the worked example

The case study is Uber's dynamic pricing. When a big event ends and demand spikes, the pricing engine adjusts in real time to balance riders and drivers. Nimit describes Kafka streaming ride requests, Flink processing them as they arrive, and Databricks for deeper analysis, with the results being smarter driver allocation, shorter waits and better pricing. It is a well-known public example rather than Booking.com internals, but it shows the whole pipeline in one picture.

## A modernisation path, not a rewrite

The most reusable slide is the roadmap. Identify your data sources (customer interactions, IoT devices, transaction logs). Add real-time ingestion with Kafka or Kinesis. Land the data in a scalable cloud data lake. Process it with serverless compute and ML. Surface results through real-time dashboards and alerts so teams can act immediately. His framing is strategic modernisation, not rip-and-replace.

He is honest about what goes wrong: latency when pipelines are not tuned, costs that climb when real-time systems are poorly architected, and security and compliance in regulated sectors such as banking and healthcare. The trends he expects next are edge computing moving analytics closer to sensors, more autonomous decision-making, and multi-cloud as the default to avoid lock-in.

## Who should watch

Engineers and product people taking their first look at streaming analytics, or anyone who needs a ten-minute framing before a bigger architecture discussion. Experienced streaming engineers will find it introductory.

## Related Conf42 talks

- [Ankit Virmani on designing streaming data pipelines](https://www.conf42.com/Cloud_Native_2024_Ankit_Virmani_streaming_data_pipelines) at Conf42 Cloud Native 2024.
- [Mark Needham (StarTree) building a real-time analytics dashboard with Streamlit, Apache Pinot and Kafka](https://www.conf42.com/Python_2022_Mark_Needham_realtime_analytics_dashboard_streamlit_apache_pinot_apache_kafka) at Conf42 Python 2022.
- [Yoav Nordmann (Tikal Knowledge) on anomaly detection with Apache Pinot and ThirdEye](https://www.conf42.com/Cloud_Native_2023_Yoav_Nordmann_anomaly_detection_apache_pinot_thirdeye) at Conf42 Cloud Native 2023.

[Watch Nimit Bhardwaj's talk](https://www.conf42.com/Cloud_Native_2025_Nimit_Bhardwaj_big_data_analytics_realtime_insights), part of [Conf42 Cloud Native 2025](https://www.conf42.com/cloud2025).

[Watch the talk on YouTube](https://youtu.be/GBxMMxGOzPc).

## Watch the talk

[Cloud-Native Analytics: Transforming Big Data into Real-Time Product Insights](https://www.conf42.com/Cloud_Native_2025_Nimit_Bhardwaj_big_data_analytics_realtime_insights) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

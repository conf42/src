# Pre-aggregate your telemetry before a thousand dashboards ask

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/ce2023/precompute-telemetry-before-the-queries-arrive

In short: Shay Lin (Confluent) at Conf42 Chaos Engineering 2023 on serving Kafka telemetry at scale by pushing predefined aggregations through Kafka Streams

Chaos experiments are only as good as the metrics you read during them, and at cloud scale the metrics platform is its own reliability problem. Shay Lin, Staff Software Engineer at Confluent, used a Conf42 Chaos Engineering 2023 talk to show how Confluent stopped answering the same telemetry query over and over: it computes predefined aggregations once, with Kafka Streams, and publishes the results back through Kafka and into Apache Druid.

It is a short talk, closer to an architecture sketch than a tutorial, and a useful one for anyone whose observability store is starting to sweat.

## Why does telemetry need its own architecture?

The abstract puts the scale up front: at Confluent, raw telemetry flows in at 5 million metrics per second. Lin starts from the SRE's view of a hypothetical global Kafka deployment, where a product manager asks to roll a feature out tomorrow and the boss asks what happens if us-west-2 goes down. Answering either needs telemetry from clients and brokers, and the questions people ask of it fall into four patterns: facts (total network bytes in the last hour), trends (CPU over seven days), diagnosis (a point-in-time value) and attribution (does the CPU trend correlate with fetch requests?).

A plain data store handles the first two. Attribution pushes you to a time-series-optimised OLAP store, and the example is Druid: data streams into segments in near real time, and a query engine fetches from the right ones.

## What breaks when everyone asks the same question?

Segments fill up constantly. Lin compares it to a stream of water filling bottles: each has a capacity, so a full one is pushed aside and a new one starts. At millions of events per second, Lin notes, you can pile up petabyte-scale data within an hour.

Meanwhile the consumers multiply: billing, SREs running continuous monitoring, and external customers who want to see their own Kafka cluster (and nobody else's). The result: repetitive queries on hot entities, rising compute and serving costs, metric definitions that must stay consistent, and more customers depending on the platform staying up. The quiet killer is the third one - billing and a customer computing the same metric two different ways.

## How do pre-aggregations fix it?

Raw segments still land in Druid. But instead of serving the same heavy query to every consumer, Confluent publishes predefined aggregations that everyone reuses. The pipeline is event-driven: when a segment fills, it emits a signal, and a set of Kafka Streams topologies picks it up.

- A central registry holds the metric definitions, so there is one answer to what a metric means.
- A global task manager splits the work into the smallest units, based on how many clusters to aggregate and the metric granularity in space and time.
- A second sub-topology runs the processing with external compute.
- The results are published to Kafka for consumers and back into Druid as aggregation segments.

One detail worth stealing: the output uses OpenTelemetry, so the pipeline has to respect counter versus gauge semantics and keep state, or consumers end up with duplicated data over time.

## What about the alternatives?

Lin is fair about other routes. Offline roll-ups are built into some stores: Apache Pinot's Star Tree index can reduce, say, five dimensions to three in background tasks, and Druid supports custom roll-up ingestion too. Online stream processing (Flink, Kafka Streams) is the other path. The lesson from their proof of concept: "your partition strategy should be highly coherent with how you're aggregating your data," Lin said at Conf42 Chaos Engineering 2023. Get that wrong and you replicate the data set through every processing step, which is slow and expensive.

The closing trade-off is a curve: the more compressed the aggregate, the narrower the use cases it serves; the more dimensions you keep, the broader. Picking which aggregations to predefine is the actual design work.

## Who should watch

Platform and observability engineers running a metrics store that serves both internal teams and customers, and anyone weighing Druid or Pinot roll-ups against a streaming pre-aggregation layer. Chaos engineers get the framing - telemetry as the foundation of experiments - but little chaos itself.

## Related Conf42 talks

- Pranay Prateek on [scaling OpenTelemetry with Kafka](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Pranay_Prateek_scaling_opentelemetry_kafka) at Conf42 SRE 2024.
- Yoav Nordmann on [anomaly detection with Apache Pinot and ThirdEye](https://www.conf42.com/Cloud_Native_2023_Yoav_Nordmann_anomaly_detection_apache_pinot_thirdeye) at Conf42 Cloud Native 2023.
- Mark Needham on [a real-time analytics dashboard with Streamlit, Pinot and Kafka](https://www.conf42.com/Python_2022_Mark_Needham_realtime_analytics_dashboard_streamlit_apache_pinot_apache_kafka) at Conf42 Python 2022.

[Watch Shay Lin's talk](https://www.conf42.com/Chaos_Engineering_2023_Shay_Lin_streaming_aggregation_cloud_scale_telemetry)

[Watch the talk on YouTube](https://youtu.be/4FqrMgPTA1s).

## Watch the talk

[Streaming Aggregation on Cloud Scale Telemetry](https://www.conf42.com/Chaos_Engineering_2023_Shay_Lin_streaming_aggregation_cloud_scale_telemetry) at Conf42 Chaos Engineering 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

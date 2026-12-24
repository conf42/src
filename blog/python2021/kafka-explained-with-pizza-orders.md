# Kafka from Python, explained one pizza order at a time

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/python2021/kafka-explained-with-pizza-orders

In short: Francesco Tisiot (Aiven.io) at Conf42 Python 2021 on Apache Kafka for event-driven apps - topics, partitions, consumer groups and Kafka Connect

Francesco Tisiot, Developer Advocate at Aiven, gave Conf42 Python 2021 an introduction to Apache Kafka for Python developers, with every concept acted out by pizza orders in Jupyter notebooks. His case for Kafka is about latency: batch pipelines add a delay between an event happening and anyone knowing about it, and for many events, a stolen credit card or a delivery rider's position, a late answer is a useless one.

It is a beginner-friendly talk that still covers the parts people get wrong in production: partitioning and ordering, offsets, and consumer groups. The managed Kafka in the demos is Aiven's, shown briefly. Everything else is plain kafka-python.

## Why not just write to the database?

The old way, as he puts it, is an application that collects a few records, pushes them to a database in a batch, and reads in batches too. The delay is the batch time, anything from milliseconds to hours. Event-driven applications react the moment something happens and usually emit events that other applications react to in turn: an order goes to the restaurant, a finished pizza summons a courier.

> "The information has value only if delivered on time."

Francesco Tisiot said that at Conf42 Python 2021, talking about the courier's GPS position. Ten minutes old, it is just trivia.

## What Kafka actually is

At heart, an append-only, immutable log. Event zero goes in, then event one, and nothing gets updated in place. If reality changes, you write a new event. Different kinds of events go in different logs, called topics. Kafka runs as a cluster of brokers, and each topic is copied across them according to its replication factor. Lose a broker and Kafka notices the missing copy and rebuilds it elsewhere.

To Kafka, an event is a key-value pair of bytes, typically up to about a megabyte. JSON is readable but repeats every field name on the wire. Avro or Protobuf with a schema registry keep the schema out of the payload. Producers need to know where the brokers are, how to authenticate and how to serialise. Consumers need the same plus which topics to read, and they commit offsets back to Kafka so a crashed consumer resumes where it stopped.

The first demo has a good gotcha. A new consumer does not see the order sent before it subscribed, because by default it starts at the end of the topic, not the beginning. Set auto_offset_reset to earliest if you want history.

## Partitions buy throughput and cost you global ordering

A topic must not be limited to one broker's disk, so it is split into partitions, and those are what actually live on the nodes. The producer picks a partition by hashing the key, so the same key always lands in the same partition. That matters because Kafka guarantees ordering only within a partition. Three events across two partitions can come back blue, red, yellow instead of blue, yellow, red. The design question becomes which events need relative ordering: all of Luigi's orders, yes; Luigi's versus Mario's, nobody cares.

The payoff is parallelism. More partitions mean more producers and more consumers working at once. Consumers in the same group split the partitions between them without overlap. In the demo, two consumers each own one partition, keys route as predicted, and when one consumer dies its partition moves to the survivor after a timeout. Retention can be set by time, by size, or both, and the first limit reached wins.

## Consumer groups and Kafka Connect

Reading a message does not delete it. Two pizza makers in one consumer group share the orders. A billing application in its own group gets a full copy at its own pace. He shows both at once, with the billing consumer reading from the earliest offset and catching the order the first consumer missed.

The last section is about writing less code. Kafka Connect moves data between Kafka and other systems with a config file: change data capture from an existing database into Kafka, or out to any JDBC database, PostgreSQL, BigQuery or S3. The demo sends records with their schema embedded, configures a JDBC sink with auto-create, and a pizza table appears in Postgres and keeps filling as new orders arrive.

As an Italian, he would like it noted that the pineapple and chocolate pizzas in the demo are allowed, just not in Italy.

## Who should watch

Python developers who keep hearing Kafka and want the mental model in under an hour, plus anyone about to choose a partition key. Seasoned Kafka operators will know all of it.

## Related Conf42 talks

- Mark Needham on [a real-time analytics dashboard with Streamlit, Apache Pinot and Kafka](https://www.conf42.com/Python_2022_Mark_Needham_realtime_analytics_dashboard_streamlit_apache_pinot_apache_kafka) at Conf42 Python 2022.
- Danica Fine on [practical pipelines and an alerting system with ksqlDB](https://www.conf42.com/Python_2023_Danica_Fine_practical_pipelines_alerting_system_ksqldb) at Conf42 Python 2023.
- Tim Spann and David Kjerrumgaard on [ML-enhanced event streaming apps](https://www.conf42.com/Python_2023_Tim_Spann_David_Kjerrumgaard_ml_enhanced_event_streaming_apps_microservices) at Conf42 Python 2023.

[Watch Francesco Tisiot's talk](https://www.conf42.com/Python_2021_Francesco_Tisiot_Apache_Kafka_event_driven_applications_streaming_platform_data_streamin)

[Watch the talk on YouTube](https://youtu.be/LCXyBzHEqFM).

## Watch the talk

[Event-driven applications: Apache Kafka and Python](https://www.conf42.com/Python_2021_Francesco_Tisiot_Apache_Kafka_event_driven_applications_streaming_platform_data_streamin) at Conf42 Python 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

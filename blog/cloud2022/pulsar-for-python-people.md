# Apache Pulsar for Python people, where the consumer picks the semantics

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/cloud2022/pulsar-for-python-people

In short: Tim Spann (StreamNative) at Conf42 Cloud Native 2022 on Apache Pulsar basics for Python developers, from schemas and functions to Presto and Flink SQL

In most messaging systems the shape of the topic decides how you consume it. At Conf42 Cloud Native 2022, Tim Spann, Developer Advocate at StreamNative, gave a Pulsar 101 for Python developers whose most useful idea is the opposite: in Apache Pulsar the consumer chooses whether a topic behaves like a Kafka-style ordered stream or a free-for-all work queue. Around that he shows schemas as plain Python classes, serverless functions, and SQL over live topics with Presto and Flink.

## Why one messaging platform instead of three?

Pulsar started at Yahoo, which could not find a single system that met all its needs and did not want to run several. The architecture separates compute from storage. Brokers route messages, cache and load-balance topic segments, and need little disk, so they scale up and down cheaply. Apache BookKeeper "bookies" hold the messages and cursors. Old data can tier off to S3-style object storage or HDFS, so replaying years of events does not mean buying years of SSDs. The metadata store is pluggable, with ZooKeeper, RocksDB and etcd implementations at the time.

## The consumer decides how a topic behaves

Subscriptions are where the flexibility lives. Exclusive and failover subscriptions give guaranteed order with a single active consumer and a standby, which is how you get Kafka-style streaming. Shared subscriptions turn the topic into a work queue: a thousand small apps grabbing whatever is next, order be damned. Key_Shared splits the difference with many active consumers but order per key; his example is change data capture with the table name as key, so every table's rows arrive in sequence.

Tim Spann said at Conf42 Cloud Native 2022: "But remember it's the consumer that decides that." The producer never has to know.

He also argues for always setting a message key, auto-generated if nothing better exists, plus properties for metadata and a producer name so you know who sent what when debugging.

## A schema is just a class

The Python demo is short. Install the `pulsar-client` library with pip, define a schema by writing a class with the weather fields, and pass it to the producer as a JSON schema; switching to Avro is a one-word change. Topic names follow Pulsar's multi-tenant layout of tenant, namespace and topic, which is how one cluster carries hundreds of thousands of topics and keeps teams apart. A loop reads a sensor, builds a record, and sends it with a key.

## Functions, protocol handlers and SQL on topics

Pulsar Functions are the Lambda or database-trigger equivalent, written in Java, Python or Go. His sentiment-analysis function parses incoming JSON and returns a sentiment to an output topic. The demo wires it to an HTML form over WebSockets: type a question, a function scores it, a separate consumer pushes the answer back to the page. By default functions run inside the broker; Function Mesh runs them on Kubernetes instead.

Protocol handlers implement MQTT, Kafka, AMQP and others in full, not as thin converters. Tim Spann said at Conf42 Cloud Native 2022: "And what's cool is it doesn't matter how your data gets into or out of pulsar, you pick the library you're comfortable with."

For queries, Pulsar SQL is Presto (Trino) underneath and reaches data already in tiered storage, including metadata such as event time, message ID and key; his count query ticks from 81 to 83 rows as the sensor keeps sending. Flink SQL runs the same select continuously, and a Flink catalog lets you join topics with other stores. Spark covers micro-batch ETL.

## Who should watch

Python developers who need messaging and have only seen Kafka, and anyone comparing streaming platforms who wants to see Pulsar's moving parts in 30 minutes. It is a 101 with a vendor advocate's enthusiasm, and the demos run live, including a slightly too warm 82-degree room.

## Related Conf42 talks

- Mary Grygleski on [event streaming with Apache Pulsar](https://www.conf42.com/Cloud_Native_2022_Mary_Grygleski_event_streaming_processing_apache_pulsar) at the same event.
- David Kjerrumgaard on [cloud-native Pulsar apps](https://www.conf42.com/Golang_2023_David_Kjerrumgaard_cloud_native_pulsar_apps) at Conf42 Golang 2023.
- Tim Spann on [real-time Pulsar apps on Kubernetes](https://www.conf42.com/Kube_Native_2022_Tim_Spann_realtime_pulsar_apps_k8) at Conf42 Kube Native 2022.

[Watch Tim Spann's talk](https://www.conf42.com/Cloud_Native_2022_Tim_Spann_apache_pulsar_development_101_python)

[Watch the talk on YouTube](https://youtu.be/RFdafFaLvBw).

## Watch the talk

[Cloud Native Apache Pulsar Development 101 with Python](https://www.conf42.com/Cloud_Native_2022_Tim_Spann_apache_pulsar_development_101_python) at Conf42 Cloud Native 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

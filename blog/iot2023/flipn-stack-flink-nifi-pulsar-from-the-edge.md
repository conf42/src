# Raspberry Pi to Flink SQL in one pipeline with the FLiPN stack

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/iot2023/flipn-stack-flink-nifi-pulsar-from-the-edge

In short: Tim Spann (Cloudera) at Conf42 IoT 2023 on the FLiPN stack, Apache Flink, NiFi and Pulsar, carrying edge sensor data into streaming SQL

Getting sensor data off a device is the easy part; getting it somewhere a SQL query can join it is where edge projects stall. At Conf42 IoT 2023, Tim Spann, Principal Developer Advocate at Cloudera, and David Kjerrumgaard, Developer Advocate at StreamNative, show the FLiPN stack: Apache NiFi to collect, Apache Pulsar to buffer, Apache Flink to process, running end to end from a Raspberry Pi 400 to a live Flink SQL query.

The pitch is that everything is Apache and already wired together. David wrote the NiFi-to-Pulsar connector, and there is a mature Flink connector for Pulsar, so the pattern is mostly configuration rather than glue code.

## Where does each piece run?

Not all of it at the edge. "You're probably not running Flink on the edge," Tim Spann said at Conf42 IoT 2023. MiNiFi, the small NiFi agent, sits on the device; Pulsar may live a level up; Flink is usually downstream, taking billions of data points and running real-time SQL on them. Tim's point is that even with all three in one Docker container on a laptop, the code and SQL do not change when you move to a real cluster.

The slides back the scale claims with two production examples: Comcast using Flink on 3B+ data points a day from 25 million customers for real-time ML predictions, and Splunk ingesting 10 petabytes a day through Pulsar for cyber-security detection.

## Why Pulsar in the middle?

David's job in the talk is the case for Pulsar, and he does not undersell it: "Everything Kafka can do but better and more is how I describe it." His list: queuing and streaming semantics from day one, infinite retention with tiered storage, dead letter queues, scheduled delivery, rebalance-free scaling with no data movement, geo-replication (it was built at Yahoo in 2012 for exactly that), multi-tenancy and encryption. Pulsar also speaks Kafka, MQTT and RabbitMQ protocols besides its own.

The number that matters for IoT is topics. Tim cites more than a million; David corrects him live: "It's actually 10 million now, Tim, I've updated that 10 million." He adds that Oxia, the ZooKeeper replacement, should push that further. That makes a topic per device, or per sensor, a reasonable design rather than a dare. The pair then argue, pleasantly, about whether anyone wants to write a SQL join across 10 million topics. The answer is the usual one: it depends on your architecture, and Pulsar no longer decides it for you.

## Why NiFi instead of a logging agent?

Logging agents are simple and edge-only. NiFi brings guaranteed delivery, back pressure, prioritised queuing, data provenance, version control and hundreds of processors. In the demo the Raspberry Pi 400 runs a MiNiFi agent that calls a shell script, which runs Python to read the sensors (carbon dioxide and volatile chemicals), then posts JSON over HTTP to a NiFi 1.24 listener. NiFi cleans it up, pushes it into a Pulsar topic, and a Flink SQL query picks it up and feeds a materialised view exposed as a REST endpoint for a dashboard. Each new reading travels the whole chain while you watch.

## What was new in NiFi 2.0?

Tim also tours the NiFi 2.0 release candidate on JDK 21. It brings Python processors, including ones for chunking documents, calling ChatGPT and writing to vector stores such as Chroma and Pinecone. A new processor listens to Slack. Process groups can run stateless, as a start-to-finish job, and parameters can come from 1Password, a database, Azure Key Vault or AWS secrets. Flow analysis rules let admins steer new users away from deprecated components.

## Who should watch

Data engineers building IoT ingestion who want a working reference pipeline, and Kafka users curious what Pulsar adds. It is an advocates' overview with a short demo, not a tuning session, and the two hosts clearly enjoy it.

## Related Conf42 talks

- Tim Spann on [Apache Pulsar development 101 with Python](https://www.conf42.com/Cloud_Native_2022_Tim_Spann_apache_pulsar_development_101_python) at Conf42 Cloud Native 2022.
- Tim Spann on [Apache NiFi 2 processors](https://www.conf42.com/Python_2024_Tim_Spann_apache_nifi_2_processors) at Conf42 Python 2024.
- Mary Grygleski on [the event-driven change data capture pattern with Apache Pulsar](https://www.conf42.com/Cloud_Native_2023_Mary_Grygleski_eventdriven_data_capture_pattern_apache_pulsar) at Conf42 Cloud Native 2023.

[Watch Tim Spann and David Kjerrumgaard's talk](https://www.conf42.com/Internet_of_Things_IoT_2023_Tim_Spann_David_Kjerrumgaard_flipn_stack_edge_ai_flink_nifi_pulsar)

[Watch the talk on YouTube](https://youtu.be/iw_F0nGanL0).

## Watch the talk

[Using the FLiPN Stack for Edge AI (Flink, NiFi, Pulsar)](https://www.conf42.com/Internet_of_Things_IoT_2023_Tim_Spann_David_Kjerrumgaard_flipn_stack_edge_ai_flink_nifi_pulsar) at Conf42 Internet of Things (IoT) 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

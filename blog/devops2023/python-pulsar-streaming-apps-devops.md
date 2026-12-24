# Python plus Apache Pulsar is enough for a one-person streaming app

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/devops2023/python-pulsar-streaming-apps-devops

In short: Tim Spann (StreamNative) at Conf42 DevOps 2023 on streaming apps in Python with Apache Pulsar, from schemas and functions to MQTT, Kafka and a Raspberry Pi

Real-time data apps usually take a team, but Tim Spann, Developer Advocate at StreamNative, argued at Conf42 DevOps 2023 that a small one can be built by one person with Python and Apache Pulsar as the hub in the middle. His talk walks through what a Pulsar message carries, how schemas, functions and protocol handlers work from Python, how to script a cluster's setup, and ends with a Raspberry Pi tracking the planes over his house in New Jersey.

As he put it: "if the application is small enough, you could do this by yourself."

## Why Pulsar as the hub?

His pitch is DevOps-shaped. Compute and storage are separate layers, so you can partition, rebalance and scale without taking things down. Clusters are managed from one place through REST endpoints, command-line tools or your automation of choice. Geo-redundancy is built in, and old data can be tiered off to cloud storage or Hadoop automatically. His community numbers: 560+ contributors, 10,000+ commits, 7,000+ Slack members and 1,000+ organisations using it.

## What goes into a message?

The value is raw bytes, so anything fits, though JSON, Avro or Protobuf are the sensible choices. Then:

- **Set a key.** It helps partitioning, compaction, lookups and debugging, and the table API can keep the latest value per key. His advice is to always set one.
- **Properties** for extra key-value pairs, within reason; "don't put a whole database in there."
- **A producer name**, otherwise you get a generated one.
- **A sequence ID**, assigned for you to keep ordering.

The schema registry is built in. In Python you define a record class, pass the schema to the producer, and Pulsar versions it; a message that doesn't match the contract is rejected. Avro, Protobuf and JSON are supported by default.

## Functions are your own little Lambda

Pulsar Functions are where Python earns its place. A function is a class with a process method called for every message; the return value goes to the output topic, a context object gives access to topics, logs and state, and logs can be routed to their own topic, which another function can consume. His example runs the VADER sentiment library on a JSON field and adds the score to the output. Deploying is one CLI command naming the Python file, class, input topics, log topic and output topic, with options such as auto-ack. Functions can run inside Pulsar, on Kubernetes, or under the open-source Function Mesh project.

## Speak MQTT, Kafka or WebSockets

Protocol handlers let existing clients talk to Pulsar unchanged: MQTT (MoP) for devices, AMQP (AoP) for older enterprise systems, Kafka (KoP) so standard Kafka libraries, Python's included, treat Pulsar as a broker, and WebSockets. He shows each from Python: Paho MQTT on port 1883, a WebSocket client sending base64-encoded payloads in a JSON envelope, and the stock kafka-python library.

## Scripting the cluster

Pulsar is multi-tenant, so setup is a short script: create a tenant, a namespace, then topics named persistent://tenant/namespace/topic (persistent means kept until acknowledged or expired). The newer Pulsar shell runs these admin and messaging commands interactively or as a batch. The Python client supports Python 3; he suggested starting new projects on 2.11 and matching older clusters otherwise. Consumers get a subscription, a cursor in the broker, so a client that reconnects resumes where it left off.

## The Raspberry Pi demo

A PiAware USB stick and antenna pick up aircraft near Newark and JFK, and a short Python app polls the device's local API, adds device stats like temperature, sets a unique key per record and sends the raw JSON to Pulsar, where a function cleans it up for Spark or Flink. A second app streams sensor readings with required fields because they land in a data lake. Others pull from WebSockets and Mastodon. Every one follows the same three steps: make a record, set a key, send it.

## Who should watch

Python developers new to streaming, and anyone choosing between Pulsar and Kafka who wants to see the developer experience. Pulsar regulars will know most of it; the code is in his GitHub, and the free Apache Pulsar in Action book he plugs covers the rest.

## Related Conf42 talks

- Tim Spann on [Apache Pulsar development 101 with Python](https://www.conf42.com/Cloud_Native_2022_Tim_Spann_apache_pulsar_development_101_python) at Conf42 Cloud Native 2022.
- David Kjerrumgaard on [cloud-native Pulsar apps](https://www.conf42.com/Golang_2023_David_Kjerrumgaard_cloud_native_pulsar_apps) at Conf42 Golang 2023.
- Mary Grygleski on [event streaming and processing with Apache Pulsar](https://www.conf42.com/Cloud_Native_2022_Mary_Grygleski_event_streaming_processing_apache_pulsar) at Conf42 Cloud Native 2022.

[Watch Tim Spann's talk](https://www.conf42.com/DevOps_2023_Tim_Spann_modern_data_streaming_apps)

[Watch the talk on YouTube](https://youtu.be/OBLRKO67xxE).

## Watch the talk

[Building Modern Data Streaming Apps with Python](https://www.conf42.com/DevOps_2023_Tim_Spann_modern_data_streaming_apps) at Conf42 DevOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

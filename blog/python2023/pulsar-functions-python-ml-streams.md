# Put the model inside the stream with Pulsar Functions in Python

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/python2023/pulsar-functions-python-ml-streams

In short: Tim Spann and David Kjerrumgaard (StreamNative) at Conf42 Python 2023 on Python microservices that run ML on Apache Pulsar event streams

A Pulsar Function is one Python method that runs every time an event lands on a topic, and that's enough to put a sentiment model in the middle of a live stream. At Conf42 Python 2023, Tim Spann, Principal Developer Advocate at StreamNative, and his colleague David Kjerrumgaard, an Apache Pulsar committer and author of Pulsar in Action, showed how to build ML-enhanced streaming apps as small Python microservices on Apache Pulsar, with Kafka, MQTT, WebSockets and Apache NiFi plugged in around them.

Spann admits up front the title is as long as he could fit. The talk is a Python client tour more than an ML talk: the models are small, the plumbing is the point.

## Why Pulsar, according to the person who wrote the book?

Kjerrumgaard takes the first part. Per his slides the project has 560+ contributors, 10,000+ commits, 7,000+ Slack members and 1,000+ organizations using it. The architectural pitch is decoupled storage and compute: brokers scale up for a burst and back down while the data stays in the storage layer (Apache BookKeeper), so topics can be repartitioned without downtime. Geo-replication has been there since Pulsar's Yahoo days in 2012, built for full-mesh replication across eight data centres, alongside replicated subscriptions and failure-aware clients that switch to a standby cluster without DNS shuffling.

Three features matter most for Python developers. The schema registry is built in, so Avro, JSON or Protobuf producers and consumers check compatibility on connect. Protocol handlers let Kafka, MQTT and AMQP clients talk to Pulsar natively; "Pulsar is the first and only messaging system that supports multiple messaging protocols natively," David Kjerrumgaard said at Conf42 Python 2023. And tiered storage offloads old data to S3, Google Cloud Storage, HDFS or NAS for 30 or 90 days or longer, and reads it back in place without rehydrating a broker first.

## A function is a lambda on a topic

Pulsar Functions are the lightweight stream processing layer, in Java, Python or Go. You implement one method; it runs for each event on the input topics, and whatever you return is published to the output topic. Third-party libraries work inside it, which is the ML hook. The example is a `Chat` class whose `process` method parses the JSON message, runs VADER's `SentimentIntensityAnalyzer` on the comment, labels it Positive or Negative and returns JSON.

Deploying it is one `pulsar-admin functions create` command: auto-acknowledge on, point to the Python file and class, the input topic, an output topic, and a log topic so anything logged through the context lands as data in a topic, not in a log file you have to go and find.

## The Python client, from hello world to OAuth

Spann's half walks through the `pulsar-client` library (2.11 at the time; `pip install` works on Mac, Windows, Raspberry Pi and Ubuntu, and only exotic hardware needs a C++ build). A producer is four lines: create a client, create a producer on a `persistent://` topic, send, close. For a cloud cluster you add SSL and `AuthenticationOauth2` with an issuer URL, private key and audience.

Schemas are Python classes extending `Record`; wrap one in `AvroSchema` or `JsonSchema` and the first send registers version one of the schema, creating the topic too if you have permission. His advice on mixing formats is blunt: "Create a new topic for everything you're doing," Tim Spann said, since a cluster can have millions of them. Consumers subscribe with a name, loop on `receive()` and acknowledge each message individually, which lets you leave an odd-looking message unacknowledged for someone to inspect later.

The same topics take other protocols: paho-mqtt for IoT devices (handy, though he warns it can be a little lossy), `websocket-client` with base64 payloads for talking to a pure JavaScript front end, and `kafka-python` pointed at Pulsar as if it were a Kafka bootstrap server.

## From stock ticks to a live table

The walk-through app takes stock trades from a REST feed, builds a `Stock` record with a timestamp-plus-UUID key, and sends it with JSON schema. A web page using jQuery and DataTables subscribes over a WebSocket with a shared subscription and adds a row for each message as it arrives. Apache NiFi does the ingest and routing around it, with guaranteed delivery, backpressure and data provenance, and it moves images and PDFs as easily as rows. Spann flags Python-based NiFi processors as coming in the next release. "But face it, most people use Python," he said.

## Who should watch

Python developers who need to get events in and out of a broker without writing a JVM service, and teams on Kafka curious what Pulsar offers. If you want deep ML, the models here are deliberately simple; the reusable part is the pattern. Spann's GitHub (tspannhw) has the sensor, thermal camera and transit examples.

## Related Conf42 talks

- Tim Spann on [Apache Pulsar development 101 with Python](https://www.conf42.com/Cloud_Native_2022_Tim_Spann_apache_pulsar_development_101_python) at Conf42 Cloud Native 2022.
- David Kjerrumgaard on [cloud-native Pulsar apps](https://www.conf42.com/Golang_2023_David_Kjerrumgaard_cloud_native_pulsar_apps) at Conf42 Golang 2023.
- Mark Needham on [a real-time analytics dashboard with Streamlit, Apache Pinot and Apache Kafka](https://www.conf42.com/Python_2022_Mark_Needham_realtime_analytics_dashboard_streamlit_apache_pinot_apache_kafka) at Conf42 Python 2022.

[Watch Tim Spann and David Kjerrumgaard's talk](https://www.conf42.com/Python_2023_Tim_Spann_David_Kjerrumgaard_ml_enhanced_event_streaming_apps_microservices)

[Watch the talk on YouTube](https://youtu.be/ptjRobC1FSw).

## Watch the talk

[Build ML Enhanced Event Streaming Apps with Python Microservices](https://www.conf42.com/Python_2023_Tim_Spann_David_Kjerrumgaard_ml_enhanced_event_streaming_apps_microservices) at Conf42 Python 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

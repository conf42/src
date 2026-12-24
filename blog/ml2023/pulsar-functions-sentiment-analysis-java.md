# Put the ML model inside the event stream with Pulsar Functions

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/ml2023/pulsar-functions-sentiment-analysis-java

In short: David Kjerrumgaard (StreamNative) at Conf42 Machine Learning 2023 on Apache Pulsar Functions in Java that run sentiment analysis on streaming tweets

You do not always need Apache Flink to add a model to a data stream. At Conf42 Machine Learning 2023, David Kjerrumgaard, Developer Advocate at StreamNative, Apache Pulsar committer and author of Pulsar in Action, showed how a Pulsar Function written in Java can bundle a third-party NLP library and score the sentiment of every tweet as it arrives, with no separate stream processing cluster.

The first half explains Pulsar and why it suits event-driven microservices; the second is a live demo you can clone.

## What do event-driven microservices need?

In an event-driven architecture, services never call each other directly. They publish events (an item placed in a cart, an order checked out) to a broker that delivers them to whoever subscribed, asynchronously and loosely coupled. Split that by business unit into microservices and you get his summary: "event driven microservices need an event bus to interact with one another," David Kjerrumgaard said at Conf42 Machine Learning 2023. The bus is also what lets those services be written in any language.

## Why Pulsar for the bus?

Pulsar started at Yahoo in 2012 as a cloud-native messaging and event streaming platform, and it supports both styles natively: classic pub/sub queuing like RabbitMQ or IBM MQ, and Kafka-style streaming. Topics live under namespaces under tenants, so a single cluster can host several departments in isolation, with security and retention policies set per namespace.

The architecture is the part he stresses. Brokers are stateless; messages are persisted to Apache BookKeeper. If a broker dies, another takes over its topics, because the data was never on it, which also lets Pulsar scale dynamically under Kubernetes. A metadata store ties it together and is pluggable: historically Apache ZooKeeper, with etcd as an option and Oxia, StreamNative's newer and more scalable store, which he recommends.

## What are Pulsar Functions?

A serverless compute framework inside Pulsar itself; think AWS Lambda wired to topics. You declare input and output topics, implement one method, and the framework handles consumers and producers. Each incoming message triggers your code, which can publish to an output topic and an optional log topic. Functions can be chained, output of one into input of the next, and run as Kubernetes pods.

They are meant for lightweight stream processing: event-driven microservices, transformations, ETL, enrichment. The SDK (Java, Python and Go) adds one-to-many output, stored state and content-based routing. For ML the key detail is packaging: every third-party library must ship inside one artifact. For Java that is an uber JAR or a NAR file; he prefers NAR.

## The demo: sentiment on a simulated stream

The [sentiment-analysis repo](https://github.com/david-streamlio/sentiment-analysis) has two Maven modules. The function implements Pulsar's `Function` interface, typed from `String` in to a user-defined `AnalyzedTweet` out, initialises an open source NLP library once behind a guard, and returns the tweet text with its sentiment. The second module is a Pulsar IO source that simulates tweets from a local file, because the Twitter API now cuts you off after about a thousand tweets a month.

After `mvn clean package` builds both NARs, he starts a local Pulsar standalone in Docker (with volumes mapped to the build target directories, and the function worker enabled, which standalone mode turns off by default). `pulsar-admin sources create` starts the simulator, a consumer confirms tweets flowing in, and `pulsar-admin functions create` deploys the function from its NAR with input and output topics. On the output topic each tweet arrives labelled neutral, positive and so on, and the `stats` command reports processing latency.

## Who should watch

Java developers who want ML inference in a streaming pipeline without running a separate processing engine, and teams already on Pulsar who have not tried Functions. The model is deliberately simple; the point is the plumbing.

## Related Conf42 talks

- Tim Spann on [Apache Pulsar development 101 with Python](https://www.conf42.com/Cloud_Native_2022_Tim_Spann_apache_pulsar_development_101_python).
- Mary Grygleski on [event streaming and processing with Apache Pulsar](https://www.conf42.com/Cloud_Native_2022_Mary_Grygleski_event_streaming_processing_apache_pulsar).
- Bogdan Sucaciu on [event-driven architectures with Apache Kafka](https://www.conf42.com/Enterprise_Software_2021_Bogdan_Sucaciu_event_driven_architectures_apache_kafka).

[Watch David Kjerrumgaard's talk](https://www.conf42.com/Machine_Learning_2023_David_Kjerrumgaard_event_streaming_apps_java_microservices)

[Watch the talk on YouTube](https://youtu.be/0UMmAvQm_H8).

## Watch the talk

[Build ML Enhanced Event Streaming Apps with Java Microservices](https://www.conf42.com/Machine_Learning_2023_David_Kjerrumgaard_event_streaming_apps_java_microservices) at Conf42 Machine Learning 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

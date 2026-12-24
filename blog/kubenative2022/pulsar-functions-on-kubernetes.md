# Pulsar on Kubernetes - stateless brokers, bookies and Function Mesh

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/kubenative2022/pulsar-functions-on-kubernetes

In short: Tim Spann (StreamNative) at Conf42 Kube Native 2022 on running Apache Pulsar on Kubernetes and building streaming apps with Pulsar Functions

Apache Pulsar fits Kubernetes well because it splits the work that a messaging system usually piles onto one node: stateless brokers route messages, BookKeeper bookies store them, and a metadata store keeps track of both. At Conf42 Kube Native 2022, Tim Spann, Developer Advocate at StreamNative, walks through that architecture and then shows how to build the apps on top, with Pulsar Functions in Python and Java deployed through Function Mesh.

Tim Spann said at Conf42 Kube Native 2022: "Pulsar, as opposed to some other streaming and messaging system, was from the very beginning designed to run natively in the cloud and in containers."

It is a short, brisk talk, more architecture tour than tutorial. The abstract mentions Apache NiFi; the talk itself sticks to Pulsar, its functions and connectors.

## Why does the split matter on Kubernetes?

Spann goes layer by layer. Protocol handlers let the same cluster speak Pulsar, Kafka, MQTT and AMQP 0.9.1. Brokers handle routing and connections; they hold a cache but no real storage, so they are stateless and easy to scale up and down with the number of messages or clients. Topics are broken into segments, which keeps them movable.

Storage lives in Apache BookKeeper. A group of bookies forms an ensemble that stores a ledger. Metadata and service discovery for both Pulsar and BookKeeper go to a pluggable metadata store: ZooKeeper historically, and now etcd too, which he points out is the natural pick on Kubernetes since you already run it. Offloading moves older data from local or Kubernetes storage to tiered storage: S3, HDFS, Azure, MinIO or anything S3-compatible.

Because data is in segments on bookies, topics can be redistributed while the cluster runs. That is the scaling point he stresses: scaling down matters as much as out, and Pulsar can shrink a cluster without someone moving data by hand. StreamNative ships Pulsar operators for this, and the monitoring is the standard Prometheus and Grafana pairing, with CLI tools and REST endpoints for admin work.

## Pulsar Functions are lambdas that read topics

The app side is Pulsar Functions, written in Java, Python or Go, with any third-party library. A function consumes from one or more input topics, runs your logic on each message and publishes to an output topic, optionally with a log topic. Inputs are not hard-coded: a new data feed that wants your spell-checking or ETL function just gets added as another input topic.

The Python example is barely Pulsar code at all. A class subclasses Function, and its process method gets the input and a context. The function runs VADER sentiment analysis on a comment and returns JSON. The context is where the platform features live: logging, shared state, and sending to other topics. In the Java weather function, the context sends a message to a topic that does not exist yet, and Pulsar creates it, as long as security allows that, with a key, properties and a schema built from a plain Java bean.

## Function Mesh and connectors

Function Mesh, another StreamNative project, is the Kubernetes-native way to run many functions and chain them into a pipeline, declared in YAML (everyone's favourite, as Spann says) and applied with kubectl. The function mesh operator connects to a Pulsar cluster that can sit in an adjacent Kubernetes cluster, so compute scales separately from data. StreamNative dogfoods functions for its source and sink connectors (MongoDB, MySQL, Kafka and more).

The demo is small: a one-pod Python app serving a page whose JavaScript opens a websocket to Pulsar and streams the data in as it arrives, plus the open-source management console browsing tenants, namespaces and topics. Pulsar is multi-tenant, so one cluster can serve, for example, a tenant for Kafka users and another for public data.

## Who should watch

Platform engineers weighing Pulsar against Kafka on Kubernetes, and developers who want to see how little code a streaming function needs. Expect architecture and code snippets, not a production runbook; the examples live in his FLiPN-Conf42-KubeNative-2022 repo on GitHub.

## Related Conf42 talks

- Tim Spann on [Apache Pulsar development 101 with Python](https://www.conf42.com/Cloud_Native_2022_Tim_Spann_apache_pulsar_development_101_python) at Conf42 Cloud Native 2022.
- Mary Grygleski on [event streaming and processing with Apache Pulsar](https://www.conf42.com/Cloud_Native_2022_Mary_Grygleski_event_streaming_processing_apache_pulsar).
- Natan Silnitsky on [migrating to multi-cluster managed Kafka with zero downtime](https://www.conf42.com/Cloud_Native_2022_Natan_Silnitsky_migrating_multi_cluster_managed_kafka_0_downtime).

[Watch Tim Spann's talk](https://www.conf42.com/Kube_Native_2022_Tim_Spann_realtime_pulsar_apps_k8)

[Watch the talk on YouTube](https://youtu.be/346PAVtrJNE).

## Watch the talk

[Building Real-time Pulsar Apps on K8](https://www.conf42.com/Kube_Native_2022_Tim_Spann_realtime_pulsar_apps_k8) at Conf42 Kube Native 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

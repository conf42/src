# Go and Apache Pulsar from go mod init to a Kubernetes pod, no Dockerfile

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/golang2023/pulsar-go-apps-buildpacks-kubernetes

In short: David Kjerrumgaard (StreamNative) at Conf42 Golang 2023 on building Pulsar producers and consumers in Go, packing them with buildpacks, and deploying to Kubernetes

Apache Pulsar does queues and streams on the same topic, and Go is a first-class client for it. At Conf42 Golang 2023, David Kjerrumgaard, developer advocate at StreamNative, Apache Pulsar committer and author of Pulsar in Action (Manning), builds a Go producer and consumer, containerises both without writing a Dockerfile, and ships them to Kubernetes with config pulled from ConfigMaps. It is an end-to-end walkthrough, from `go mod init` to `kubectl logs`.

## What makes Pulsar different from Kafka or RabbitMQ?

Pulsar started at Yahoo in 2012, and its party trick is a two-tier architecture. The brokers that serve messages are stateless, and the data lives in a separate layer built on Apache BookKeeper, whose storage nodes are called bookies. A metadata store ties the two together. Because no broker owns any data, any broker can serve any topic, load rebalances on its own, and you scale brokers and storage separately, which plays nicely with Kubernetes autoscaling.

The same split gives tiered storage (offload old data to S3 and keep it for much longer, more cheaply), geo-replication and multi-tenancy from day one. Data is organised as tenant, then namespace (topics that share policies), then topic. On the client side, pluggable protocol handlers let MQTT, RabbitMQ, Kafka and native Pulsar clients publish to or consume from the same topic. Four subscription types pick your semantics: exclusive, failover and key-shared give ordered, Kafka-style streaming, and shared gives a classic work queue.

## Why Go for Pulsar apps?

The official Go client covers producers, consumers and readers, and Go is one of the three languages supported by Pulsar Functions, the lightweight serverless framework David compares to AWS Lambda. He doesn't cover Functions in this talk, but flags them as the next thing to try.

## The producer and the consumer

The code is deliberately plain. Both apps read their settings (broker URL, topic, subscription name) from a properties file through a small utility module, so nothing about the cluster is hard-coded. The producer creates a client, then a producer on `public/default/purchases`, and loops forever, sending a message every 5 seconds: a username as the key, a purchased item (a book, an alarm clock, batteries, a gift card) as the raw byte payload.

The consumer subscribes to the same topic with a named subscription and reads from a message channel. Each message is printed and then acked, so the broker won't redeliver it; a negative ack asks for redelivery when processing fails. The named subscription is what lets a consumer that disconnects pick up exactly where it left off, which the demo shows more than once as message IDs carry on across restarts.

## Containers without a Dockerfile

For packaging David uses Cloud Native Buildpacks instead of Docker. "Instead, buildpacks automatically detect the language and framework your application is using and will automatically containerize it for you with a single command," David Kjerrumgaard said at Conf42 Golang 2023. One `pack build` per app, with a builder image, detects Go, fetches a Go runtime and builds the binary inside a cached layer. The first run spends a while downloading the builder, and that wait is in the video. Both images run locally under Docker before he tags them and pushes them to Docker Hub.

## Kubernetes, with config outside the image

The deployment manifest puts producer and consumer in one pod as two containers. The properties files become two ConfigMaps (`kubectl create configmap` from the files) mounted where the apps expect them, so you can point at another broker or topic without rebuilding. Then `kubectl apply`, `describe` to check images, limits and mounts, and `logs` per container: the producer publishing every 5 seconds, the consumer keeping up.

## Who should watch

Go developers new to Pulsar who want a working mental model of the architecture and a template for a deployable app. Expect a narrated walkthrough, not a production design. The speaker works at StreamNative, a Pulsar company, but the talk sticks to open source Apache Pulsar and buildpacks.

## Related Conf42 talks

- Tim Spann and David Kjerrumgaard on [the FLiPN stack with Flink, NiFi and Pulsar](https://www.conf42.com/Internet_of_Things_IoT_2023_Tim_Spann_David_Kjerrumgaard_flipn_stack_edge_ai_flink_nifi_pulsar).
- Mary Grygleski on [event streaming and processing with Apache Pulsar](https://www.conf42.com/Cloud_Native_2022_Mary_Grygleski_event_streaming_processing_apache_pulsar).
- Lorna Mitchell on [Go and Apache Kafka](https://www.conf42.com/Golang_2021_Lorna_Mitchell_go_big_apache_kafka_open_source), the other way to stream from Go.

[Watch David Kjerrumgaard's talk](https://www.conf42.com/Golang_2023_David_Kjerrumgaard_cloud_native_pulsar_apps)

[Watch the talk on YouTube](https://youtu.be/Qzq52ADcBD8).

## Watch the talk

[Let's Go Build Cloud Native Pulsar Apps with Go](https://www.conf42.com/Golang_2023_David_Kjerrumgaard_cloud_native_pulsar_apps) at Conf42 Golang 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

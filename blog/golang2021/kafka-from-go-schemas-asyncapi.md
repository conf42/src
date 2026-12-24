# Kafka is a log, and Go makes you want schemas for it

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/golang2021/kafka-from-go-schemas-asyncapi

In short: Lorna Mitchell (Aiven.io) at Conf42 Golang 2021 on Apache Kafka from Go, Avro schemas with a registry, and describing streams with AsyncAPI

Apache Kafka will happily store whatever bytes you hand it, and that is exactly the problem. At Conf42 Golang 2021, Lorna Mitchell, Developer Advocate at Aiven, gave [a practical tour of Kafka for Go developers](https://www.conf42.com/Golang_2021_Lorna_Mitchell_go_big_apache_kafka_open_source): the mental model, a producer and consumer in Go, the tools she keeps around for poking at topics, and then the part most intros skip, enforcing a payload format with Avro and a schema registry and describing the whole thing with AsyncAPI.

The examples come from a public repo for an imaginary factory, Thingum Industries, whose machines (the MagicMaker3000 among them) report oven temperatures as JSON.

## What is Kafka, if not a database or a queue?

Her framing is the one worth stealing for your next onboarding doc. Lorna Mitchell said at Conf42 Golang 2021: "We know it isn't a database and it isn't a queue, although it can look a bit like both of those concepts. I think it's a log."

From there the pieces fall into place. Producers append to a topic, data is immutable once written, consumers read. Topics are sharded into partitions, usually by message key, for two reasons: spreading data across the cluster, and keeping order, since order is preserved within a partition. The rule she repeats until it sticks is one consumer per consumer group per topic partition. Her railway example makes consumer groups concrete: one sensor reading feeds both the platform arrivals board and the control room map, each its own group. Replication factor is set per topic and applied per partition, and the more precious the data, the higher it should go.

One number to remember: the typical maximum message size is one megabyte. In her words, if you're sending files, you're doing it wrong.

## How much Go does a producer take?

Not much. She uses confluent-kafka-go for the client, with a shout-out to Shopify's Sarama as another good option. The producer is a config map with the broker URI from an environment variable plus SSL certificate paths for a hosted cluster (a local Docker Kafka needs none of that), a deferred close, then a struct marshalled to JSON and handed to `Produce`. The consumer is similar: a group id, `auto.offset.reset` set to earliest so it reads the topic from the beginning (handy for re-auditing transactions, and for conference demos), and a `ReadMessage` loop.

For poking at a cluster she keeps three things handy: the shell scripts that ship with Kafka, kafkacat as a single CLI for producing and consuming, and Kafdrop, a web UI that runs from a Docker container. Hosted platforms usually have their own topic browser too.

## Why do schemas matter more in Go?

Kafka does no validation and no transformation: rubbish in, rubbish out. Schemas are optional, but compressed formats like Protobuf and Avro need one, and she finds them most useful when several teams share a topic. Lorna Mitchell said at Conf42 Golang 2021: "When you come to do it from go, the schema becomes oh, we should all do it this way."

Avro strips repeated field names and compresses the payload, which helps under that one-megabyte ceiling. The producer registers the schema with a registry, then prepends a zero byte and a four-byte schema id to the serialised record; the consumer reads the id, fetches the schema and rebuilds the message. Her registry is Karapace, Aiven's open source one, and the Go side uses srclient for the registry plus gogen-avro, which turns an `.avsc` file into a `MachineSensor` struct that knows how to serialise itself, doc strings carried over as comments.

Her rules for evolving schemas are short: aim for backwards-compatible changes, rename by adding the new field and keeping the old one, optional fields are safe, every change is a new version, and Avro's defaults and aliases help.

## Where does AsyncAPI fit?

The closing section treats internal consumers a few hops away on the org chart as third parties. AsyncAPI, the sister spec to OpenAPI for event-driven systems, describes brokers and auth, topics and whether you publish or subscribe, and payloads, and a `$ref` can point straight at the Avro schema file. From that one document you can generate code, integrations and documentation with the examples rendered beside the fields.

## Who should watch

Go developers about to touch their first Kafka topic, and anyone whose team argues about message formats in Slack. If you already run a schema registry in production, the Avro wire-format walkthrough and the AsyncAPI section are still worth the time.

## Related Conf42 talks

- Bogdan Sucaciu on [event-driven architectures with Apache Kafka](https://www.conf42.com/Enterprise_Software_2021_Bogdan_Sucaciu_event_driven_architectures_apache_kafka) at Conf42 Enterprise Software 2021.
- Francesco Tisiot on [Apache Kafka for event-driven applications](https://www.conf42.com/Python_2021_Francesco_Tisiot_Apache_Kafka_event_driven_applications_streaming_platform_data_streamin) at Conf42 Python 2021.
- David Kjerrumgaard on [cloud native Apache Pulsar apps in Go](https://www.conf42.com/Golang_2023_David_Kjerrumgaard_cloud_native_pulsar_apps) at Conf42 Golang 2023.

[Watch Lorna Mitchell's talk](https://www.conf42.com/Golang_2021_Lorna_Mitchell_go_big_apache_kafka_open_source)

[Watch the talk on YouTube](https://youtu.be/hl98ShsDQ4k).

## Watch the talk

[Go Big with Apache Kafka](https://www.conf42.com/Golang_2021_Lorna_Mitchell_go_big_apache_kafka_open_source) at Conf42 Golang 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

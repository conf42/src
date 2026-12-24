# A Raspberry Pi, Kafka and 120 dry readings keep the houseplants alive

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/python2023/houseplant-alerts-kafka-ksqldb-telegram

In short: Danica Fine (Confluent) at Conf42 Python 2023 on an event-driven houseplant alerting pipeline with a Raspberry Pi, Apache Kafka, ksqlDB and Telegram

Danica Fine owns three or four dozen houseplants, and after going back to the office she came home to a badly wilted one she'd forgotten to water that morning. At Conf42 Python 2023, the Senior Developer Advocate at Confluent showed what an engineer does next instead of buying a gadget: a Raspberry Pi with soil moisture sensors, Apache Kafka, a ksqlDB query and a Telegram bot that messages her when a plant is genuinely dry.

It's the most fun way to learn the three pieces every streaming pipeline needs (getting data in, processing it, getting it out), and she says as much at the end.

## Kafka in three words

Before the build, a compact primer. Her definition of Kafka is a distributed event streaming platform, and each word gets a section. Streaming, as in the shift from batch to real-time processing. Event, which is the mindset: "In order to use Kafka successfully, you really need to start thinking in events," Danica Fine said at Conf42 Python 2023. An event has a when, a who or what, and supporting details: her umbrella plant at 2:30pm yesterday, 19% moisture. And events are immutable; watering the plant to 70% doesn't erase yesterday's dry reading, it just appends a new fact.

Distributed covers the rest. Topics are split into partitions, which are the immutable append-only logs; consumers track position with an offset and can share partitions or read independently from the start. A topic is a log, not a queue: reading doesn't delete anything. Partitions spread across brokers for parallel consumption, and replication (factor three in her example) promotes a follower when a broker dies.

## The hardware fine print

To avoid running infrastructure on her first hardware project she used Confluent Cloud for Kafka, managed Kafka Connect and ksqlDB in the browser. The sensors are I²C capacitive moisture sensors, a couple of dollars each, wired through a breadboard onto one input channel and addressed individually. The catch she didn't read in advance: the address can only be set to one of four values, so the first version monitors four plants.

Readings get an Avro schema (moisture percentage, the temperature the sensor gives for free, and a plant ID), because schemas tell downstream systems what to expect. Since she owns the code on the Pi, the producer API beats Kafka Connect: the script uses the confluent-kafka Python library and a serializing producer, looping every 30 seconds over the sensors.

Plant metadata (scientific, common and given names, and low and high moisture thresholds) also goes in through a producer, a slightly guilty choice for slow-changing reference data that would normally live in a database. With four plants, a database was overkill. Working out each plant's thresholds took a fair amount of letting plants dry out and checking the numbers.

## Making the Pi event-driven too

The first version had a hard-coded sensor-to-plant mapping in the collection script, so swapping a plant meant running a script, editing code and moving a sensor. She fixed both ends with Telegram. A bot built with the Python Telegram library walks her through a conversation (essentially a finite state machine of handlers, one per field) and produces new plant metadata to Kafka from her phone. A second conversation writes sensor-to-plant mappings to their own compacted topic, which keeps the latest value per key.

The collection script then consumes that topic with a non-committing consumer that always starts from the earliest offset, so the script stays stateless: on start-up it blocks until it has mappings for all four sensors, then checks for new ones between readings. A moved sensor propagates within 30 seconds.

## Six-hour windows and EMIT FINAL

Processing happens in ksqlDB, which she picks over hand-rolled consumers and Kafka Streams (Java and Scala) because it's SQL and runs in the Confluent Cloud console. Metadata becomes a table keyed by plant ID, readings a stream; thanks to Avro and the schema registry she typed only the key, not the ten or so fields. A stream-table inner join with `EMIT CHANGES` enriches every reading as it arrives.

The alert query is where the domain thinking shows. A reading every 30 seconds would mean an alert every 30 seconds, and the cheap sensors throw false highs and lows, though the trend is clearly downward. So: tumbling six-hour windows, count readings below the plant's low threshold per plant, and fire if there are at least 120, an hour's worth. `EMIT FINAL` waits for the window to close before emitting, so she gets one message per plant per six hours at most. "I love this feature," she said.

The last hop is the fully managed HTTP Sink connector in Confluent Cloud, pointed at the Telegram bot endpoint for her chat ID, pulling the alert text out of each message.

## Who should watch

Python developers who've heard of Kafka but never built anything with it, and anyone who wants a home project that teaches producers, consumers, compaction, windowed aggregation and connectors in one go. Her Linktree points to the collection scripts, bot and SQL.

## Related Conf42 talks

- Francesco Tisiot on [Apache Kafka for event-driven applications](https://www.conf42.com/Python_2021_Francesco_Tisiot_Apache_Kafka_event_driven_applications_streaming_platform_data_streamin) at Conf42 Python 2021.
- Tim Spann and David Kjerrumgaard on [ML-enhanced event streaming apps with Python microservices](https://www.conf42.com/Python_2023_Tim_Spann_David_Kjerrumgaard_ml_enhanced_event_streaming_apps_microservices) at Conf42 Python 2023.
- Bogdan Sucaciu on [event-driven architectures with Apache Kafka](https://www.conf42.com/Enterprise_Software_2021_Bogdan_Sucaciu_event_driven_architectures_apache_kafka) at Conf42 Enterprise Software 2021.

[Watch Danica Fine's talk](https://www.conf42.com/Python_2023_Danica_Fine_practical_pipelines_alerting_system_ksqldb)

[Watch the talk on YouTube](https://youtu.be/Sj5E_L2BMxo).

## Watch the talk

[Practical Pipelines: A Houseplant Soil Alerting System with ksqlDB](https://www.conf42.com/Python_2023_Danica_Fine_practical_pipelines_alerting_system_ksqldb) at Conf42 Python 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

# From a $70 Raspberry Pi AI Kit to Iceberg tables, all on open source

Conf42 Blog, 2026-12-08. https://www.conf42.com/blog/iot2024/open-source-iot-pipeline-pi-to-iceberg

In short: Tim Spann (Zilliz) at Conf42 Internet of Things (IoT) 2024 on building IoT apps with Raspberry Pi, MQTT, Kafka, Apache NiFi 2 and Flink SQL

A Raspberry Pi with a 13 TOPS AI accelerator costs about $70 now, which makes edge AI a hobby budget item. At Conf42 Internet of Things (IoT) 2024, Tim Spann, Principal Developer Advocate at Zilliz, tours the open source stack he uses to get IoT data from that kind of device into a cloud data lake: MQTT and Kafka for transport, Apache NiFi 2 for routing and provenance, Flink SQL for streaming analytics, and Apache Iceberg at the end. Then he runs it live, waving at a pose-estimation camera.

It is a sampler, as Spann says up front: lots of devices, lots of options, links to his back catalogue for depth. If you have seen his earlier Conf42 talks, this is the 2024 hardware refresh.

## How much compute fits at the edge now?

The device section is a quick benchmark tour. The Raspberry Pi 5 with 8 GB of RAM plus the AI Kit's Hailo-8L module gives you 13 TOPS; the newer AI Kit+ doubles that to 26. Spann remembers when a powerful NVIDIA device gave you 10. At the top end, NVIDIA's Jetson AGX Orin offers 275 TOPS, 2,048 cores and 64 GB of RAM; his old Jetson Xavier NX manages 21.

His conclusion is the useful bit: an edge device is now a server. With 64-bit CPUs, containers, lots of RAM and fast Wi-Fi, it can sit in a vehicle or a robot and aggregate data from a mesh of tiny, low-power sensors before shipping it on over Kafka, MQTT or Pulsar.

On the AI side he demos Hailo's pose estimation, which tracks 17 keypoints per person (eyes, ears, shoulders, joints), and points at small language models such as Hugging Face's SmolLM, at 1.7 billion parameters, for local decisions where a round trip to the cloud takes too long.

## What does the pipeline look like?

Two small devices feed the demo. An Adafruit FunHouse, with a 240 MHz processor and a few MB of RAM, reads its sensors and publishes JSON over MQTT. A Raspberry Pi with breakout sensors sends richer records. Spann's habit is worth copying: every raw message carries a timestamp, a unique ID, the host, its MAC address and remaining disk, alongside the sensor readings, so you can debug a device from its data.

From there the options branch: MQTT into a Pulsar or Kafka server, Kafka Connect or Snowpipe into Snowflake, files dropped into S3, JDBC straight into a warehouse, or Flink SQL aggregating the stream into Iceberg. He also shows a table built automatically from a single sample JSON file, then used as the schema to validate incoming data.

## Why NiFi sits in the middle

Apache NiFi gets the most airtime. IoT data is sparse, bursty, sometimes broken and often in odd formats, and NiFi handles guaranteed delivery, buffering, back pressure and prioritised queues, so an overheating alert can jump ahead of the routine readings. NiFi 2 adds Python processors and runs on JDK 21+. "Java is back," as Spann puts it.

The feature he calls the killer is provenance and lineage: when data arrived, its size, what touched it, the Kafka offset and partition. Push that into tables and keep it in Iceberg in cold storage, and when someone asks where the training data for a model came from, you have the answer.

He shows two custom Python processors: one that converts an address into latitude and longitude with geopy and OpenStreetMap, because sensors exist somewhere and location drives joins; and one that turns a GTFS transit feed, Boston's buses in the demo, into JSON.

## The live demo

Sensor readings flow into Kafka and on to a notebook; NiFi consumes the same topic and shows each record with its provenance; the pose-estimation Pi samples frames to a separate Kafka topic and posts them to Slack. He learnt the hard way to sample: sending every frame was too much. As he signs off, "as long as we have enough cats involved, we'll be in a good place," Tim Spann said at Conf42 Internet of Things (IoT) 2024.

## Who should watch

Data engineers who have been handed an IoT project, and makers who want their Raspberry Pi data in something sturdier than a CSV. It is a breadth-first tour; for depth on any one piece, follow his links or the related talks below.

## Related Conf42 talks

- Tim Spann and David Kjerrumgaard on [the FLiPN stack for edge AI](https://www.conf42.com/Internet_of_Things_IoT_2023_Tim_Spann_David_Kjerrumgaard_flipn_stack_edge_ai_flink_nifi_pulsar) at Conf42 IoT 2023.
- Tim Spann on [building Apache NiFi 2.0 Python processors](https://www.conf42.com/Python_2024_Tim_Spann_apache_nifi_2_processors).
- Guillermo Ruiz on [the largest Raspberry Pi Kubernetes PostgreSQL cluster](https://www.conf42.com/Internet_of_Things_IoT_2024_Guillermo_Ruiz_raspberrypi_kubernetes_postgresql), from the same event.

[Watch Tim Spann's talk](https://www.conf42.com/Internet_of_Things_IoT_2024_Tim_Spann_opensource_build)

[Watch the talk on YouTube](https://youtu.be/Vgr1wnzxxB8).

## Watch the talk

[Building IoT Applications With Open Source](https://www.conf42.com/Internet_of_Things_IoT_2024_Tim_Spann_opensource_build) at Conf42 Internet of Things (IoT) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

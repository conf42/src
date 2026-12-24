# Your analytics are clean, and stuck upstream of everything that needs them

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/platform2024/streaming-plane-bridges-the-data-divide

In short: Hubert Dulay (StarTree) at Conf42 Platform Engineering 2024 on the streaming plane, the layer that bridges operational and analytical data

Your data warehouse holds the cleanest, best-governed copy of your data, and your applications can barely touch it. At Conf42 Platform Engineering 2024, Hubert Dulay, Developer Advocate at StarTree and author of the O'Reilly books Streaming Data Mesh and Streaming Databases, argues for a third data plane, the streaming plane, that sits between operational and analytical systems and serves real-time data products to both.

It is a conceptual talk: a vocabulary and an architecture, not a demo. If you build data platforms, the vocabulary is worth having.

## What is the data divide?

Dulay starts with the two planes everyone already runs. The operational plane is microservices on row-based OLTP databases, built for inserts, updates, deletes and single-row lookups. The analytical plane is data lakes, warehouses and lakehouses on columnar OLAP stores, built for aggregations and joins. Data flows left to right through ETL or ELT, getting cleansed, enriched and obfuscated on the way.

The insights are supposed to flow back to the applications, to make revenue or stop losing it. That return trip is the problem. "Moving data from analytical to operational is hard. It's an upstream path," Hubert Dulay said at Conf42 Platform Engineering 2024. Columnar stores and Parquet files are great for scanning a few columns over billions of rows and miserable at handing back complete records. In his words, "OLAPs don't like to return all rows and columns." Reverse ETL and data activation tools exist precisely to paddle against that current.

## Data gravity is why the warehouse keeps getting heavier

His second concept borrows from astronomy. Accumulated data behaves like a planet: its mass pulls in services and applications the way a planet pulls in moons. In a classic architecture every operational system feeds the one analytical planet, which grows heavier with history and slower to answer. The streaming plane works like a ring of satellites, processing data closer to its source so not everything has to fall into the warehouse before anyone can use it.

## What actually lives in the streaming plane?

Five kinds of system, by his inventory:

- **Connectors** moving data between sources and sinks.
- **Streaming platforms** such as Kafka, Redpanda and Pulsar, the backbone that distributes and routes streams.
- **Stream processing frameworks** transforming data in motion.
- **Streaming databases** storing and serving streams.
- **Real-time OLAP stores** answering analytical queries on fresh data with low latency and high concurrency, the category StarTree's Apache Pinot plays in.

Serving comes in two flavours. Synchronous: a client queries a streaming database or real-time OLAP store and waits for the answer. Asynchronous: a client subscribes to a Kafka topic and reacts to changes as they arrive, so no update is missed.

## Materialized views are the dial between latency and flexibility

The most useful idea in the talk is how push and pull queries share the work. In batch databases a materialized view is a cached query result refreshed on a schedule. In stream processing it is updated continuously and incrementally as events arrive. A push query does the heavy lifting of building the view; clients then either subscribe to its changes or run pull queries against it.

Dulay draws this as a spectrum. Lean on push queries and pre-computed views and you get low latency but rigid queries, the right trade for user-facing features that need instant updates. Lean on pull queries and you get ad hoc flexibility at the cost of latency, because the serving engine does more work per request. The materialized view sits in the middle, and where you put the dial is a product decision, not a database one.

## Replicate globally, consume locally

The last piece is geography. If the operational data lives in EMEA and the consumers sit in APAC, you do not want APAC services reaching across the planet for every read. Replicate the Kafka topics between regions instead, and local applications consume a stream that is still a stream, bounded only by the speed of light. Combine that with a streaming data catalog (table definitions, validation rules, data types, lineage) and you get virtual data products: discoverable, subscribable, served locally even when the source is remote. His summary also makes a bet worth noting: SQL as the universal language of the streaming plane.

## Who should watch

Platform and data engineers who own both a Kafka cluster and a warehouse and keep building one-off pipes between them. Dulay's framing gives you words for a design review. Skip it if you want benchmarks or code; there are none.

## Related Conf42 talks

- Elad Leev on [pushing a streaming platform to its limits](https://www.conf42.com/Chaos_Engineering_2024_Elad_Leev_pushing_streaming_platform) at Conf42 Chaos Engineering 2024.
- Yoav Nordmann on [anomaly detection with Apache Pinot and ThirdEye](https://www.conf42.com/Cloud_Native_2023_Yoav_Nordmann_anomaly_detection_apache_pinot_thirdeye) at Conf42 Cloud Native 2023.
- Mary Grygleski on [event streaming with Apache Pulsar](https://www.conf42.com/Cloud_Native_2022_Mary_Grygleski_event_streaming_processing_apache_pulsar) at Conf42 Cloud Native 2022.

[Watch Hubert Dulay's talk](https://www.conf42.com/Platform_Engineering_2024_Hubert_Dulay_streaming_plane)

[Watch the talk on YouTube](https://youtu.be/L8lt7nheNXA).

## Watch the talk

[The Streaming Plane](https://www.conf42.com/Platform_Engineering_2024_Hubert_Dulay_streaming_plane) at Conf42 Platform Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

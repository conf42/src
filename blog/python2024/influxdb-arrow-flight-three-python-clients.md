# Three Python ways to pull Arrow tables out of InfluxDB 3

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/python2024/influxdb-arrow-flight-three-python-clients

In short: Anais Dotis-Georgiou (InfluxData) at Conf42 Python 2024 on querying InfluxDB 3 over Apache Arrow Flight from Python, and why columnar storage suits time series

InfluxDB 3 speaks Apache Arrow end to end, which means any Python code that can talk Arrow Flight can query it and get a columnar table back. At Conf42 Python 2024, Anais Dotis-Georgiou, Developer Advocate at InfluxData, compares the three clients you can use to do that, explains why the FDAP stack (Flight, DataFusion, Arrow, Parquet) sits under the database, and shows three open source projects built on top.

It is a vendor talk about the speaker's own company's database, and a friendly one: the point is interoperability, so much of it applies to any Arrow Flight data store.

## What makes time series data different?

Anais starts with the basics. A single stock price means little; the trend over time is what you act on. Time series comes in two kinds: metrics, measured at regular intervals (a vibration reading every second), and events, which are unpredictable but can be aggregated into metrics, such as machine faults per day.

A time series database, in her framing, needs four things: time-ordered data, high write throughput (an industrial vibration sensor writes around 10,000 points per second), efficient queries and aggregations over time ranges, and horizontal scalability. Her benchmark figure for InfluxDB v3: at a dimensionality of 160,000, around 329 million rows per hour, or 4 million values per second.

## Why columnar, and why Arrow?

Arrow is the in-memory columnar format, Arrow Flight moves large Arrow datasets over the network, Parquet is the durable columnar file format on disk, and DataFusion is the query engine that lets you use SQL or InfluxQL. Her sidebar on columnar storage is the clearest explanation in the talk. To find the max of one field in row storage, you walk every row and every column. Store by column and you scan one block. Neighbouring values share a type and, in time series, often the same value: a room's temperature sampled every minute barely moves. That makes compression cheap and lets scans use SIMD instructions.

The open stack is also an ecosystem play. Dremio uses Arrow and Flight; many ML tools read Parquet. "When you contribute to these upstream projects, then so many other tools benefit from it," Anais Dotis-Georgiou said at Conf42 Python 2024.

## Which client should you use?

The three options, all in the talk with code:

- **The plain Arrow Flight client** (`pip install pyarrow`): create a `FlightClient` with a gRPC TLS URL, build a JSON ticket holding the namespace, the SQL query and the query type, call `do_get`, `read_all()`, and convert to pandas. The query type can be switched to InfluxQL, and the boilerplate is database agnostic.
- **The Arrow Flight SQL client** (`pip install flightsql-dbapi`): wraps the Flight client. Execute a query to get flight info, take the ticket from the first endpoint, request the Arrow stream, read it into a PyArrow table. The catch she flags: Flight SQL returns streams, and how streams come back differs a good deal between languages, which makes reusable boilerplate across databases harder.
- **The InfluxDB v3 Python client** (`influxdb_client_3`): also a wrapper over Flight, with `InfluxDBClient3` and a `query` method where you pick `sql` or `influxql` and a return mode, including pandas and Polars dataframes, ready for forecasting or anomaly detection libraries.

The abstract also promises building a CLI; the talk does not get to that.

## What can you build with it?

Three projects from the InfluxCommunity GitHub organisation:

- **Grafana**: InfluxData contributed a Flight SQL plugin, so any Arrow Flight data store can feed Grafana dashboards. The InfluxDB 3 Quick Starts repo shows it alongside the InfluxDB-specific plugin.
- **Mage**: an open source data pipeline tool she describes as an alternative to Apache Airflow, used here for anomaly detection on machine data with half-space trees, including a small interface to inject anomalies and trigger alerts.
- **Quix**: Python-controlled event streaming on Kafka. Robot arms publish over MQTT to a HiveMQ broker, data lands in InfluxDB, Quix runs an autoencoder model stored on Hugging Face for anomaly detection, and Grafana shows the results.

## Who should watch?

Python developers moving to InfluxDB 3 who want to know which client to install, and data engineers curious what Arrow Flight looks like in practice. If you already query Flight endpoints daily, the sidebar on columnar storage is the part to send your colleagues.

## Related Conf42 talks

- Anais Dotis-Georgiou on [time series database application architecture](https://www.conf42.com/Python_2023_Anais_DotisGeorgiou_time_series_database_application_architecture) at Conf42 Python 2023.
- Anais Dotis-Georgiou on [Quix and Hugging Face](https://www.conf42.com/Machine_Learning_2024_Anais_DotisGeorgiou_quix_hugging_face) at Conf42 Machine Learning 2024.
- Matt Harrison on [Polars, the optimised dataframe library](https://www.conf42.com/Machine_Learning_2023_Matt_Harrison_polars_optimized_dataframe_library) at Conf42 Machine Learning 2023.

[Watch Anais Dotis-Georgiou's talk](https://www.conf42.com/Python_2024_Anais_DotisGeorgiou_apache_flight_influxdb)

[Watch the talk on YouTube](https://youtu.be/O10ZtBsAMtA).

## Watch the talk

[Leveraging the Apache Flight Python Client and InfluxDB](https://www.conf42.com/Python_2024_Anais_DotisGeorgiou_apache_flight_influxdb) at Conf42 Python 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

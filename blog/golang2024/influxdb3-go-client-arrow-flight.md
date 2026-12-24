# Writing and querying InfluxDB 3.0 from Go, over Arrow Flight

Conf42 Blog, 2026-12-15. https://www.conf42.com/blog/golang2024/influxdb3-go-client-arrow-flight

In short: Anais Dotis-Georgiou (InfluxData) at Conf42 Golang 2024 on the InfluxDB 3.0 Go client, line protocol, upserts and SQL queries over Arrow Flight

A single temperature reading is boring. Ten thousand of them per second from one vibration sensor is a database problem. At Conf42 Golang 2024, Anais Dotis-Georgiou, Developer Advocate at InfluxData, explains why time series needs its own kind of database, how InfluxDB 3.0 is built on Apache Arrow and friends, and how to write and query it from Go with the influxdb3-go client, which wraps the Arrow Flight client.

Honest scope: the abstract talks about building a client on Arrow Flight, but the talk is about using the official Go client that already does that for you. It is a vendor talk and a practical getting-started guide.

## Why does time series need its own database?

Time series data is anything with a timestamp, from stock prices to sensors measuring vibration, temperature or pressure, to the DevOps and network monitoring data the virtual world produces. The catch, as Anais Dotis-Georgiou said at Conf42 Golang 2024, is that "individual points are not really that valuable." The trend is what matters, which makes it a different shape from relational data, where one row usually holds everything you need.

She splits it into metrics, which arrive at regular intervals (an accelerometer read every second), and events, which do not (a machine fault). Count faults per day and the event becomes a metric.

A time series database then needs four things: timestamped ingest with time-ordered queries, very high write throughput, fast aggregations over time ranges, and horizontal scalability. Her throughput example: an industrial vibration sensor can produce up to 10 kHz, that is 10,000 points per second, and you rarely have just one.

## What is InfluxDB 3.0 built on?

Open Apache projects. DataFusion is the query engine, which is why you can query with SQL. Apache Arrow is the in-memory columnar format, a good fit because monitoring data repeats a lot (room temperature rarely changes), so columns compress cheaply, and finding a minimum or maximum over millions of points does not mean scanning every row. Parquet is the durable file format, with Iceberg support on the way. The pitch is interoperability rather than lock-in, unlike older data historians.

## How do you write data from Go?

You need an InfluxDB Cloud 3.0 account (the free tier works), a database, also called a bucket, which in InfluxDB carries a retention policy (30 days by default), and an API token, either all-access or scoped to a bucket. Then go get the influxdb3-go package and create the client from the host URL, token and database, read from environment variables.

Writes go through the write endpoint in line protocol: a measurement, tags, fields and an optional timestamp, generated at write time if missing. Her example is a stat measurement with a unit tag set to temperature and avg and max fields. Tags are for metadata and fields for the values, though both end up as columns, so the distinction is mostly organisational. Go users will more likely build points with NewPoint and pass one or many to WritePoints; writes are synchronous.

The one rule worth remembering: a field can be upserted, a tag cannot. Write the same measurement, tags and timestamp with new field values and the old values are overwritten. Change a tag value and you have created a new series instead, which makes sense when the tag is a sensor ID.

## And queries?

SQL by default: select from stat for the last five minutes where unit is temperature, call Query, iterate over the rows. QueryWithOptions lets you pick the query type explicitly, Flight SQL or InfluxQL, the SQL-like language v1 users know, for example to run SHOW MEASUREMENTS. Under the hood, Arrow Flight over gRPC gives efficient serialisation and bidirectional streaming, which is what makes pulling large result sets fast.

## Who should watch?

Go developers starting with InfluxDB 3.0, and anyone curious how Arrow, DataFusion and Parquet fit together in a real database. Full examples live in the InfluxCommunity organisation on GitHub.

## Related Conf42 talks

- Anais Dotis-Georgiou on [Apache Arrow Flight and InfluxDB from Python](https://www.conf42.com/Python_2024_Anais_DotisGeorgiou_apache_flight_influxdb) at Conf42 Python 2024.
- Anais Dotis-Georgiou on [time series database application architecture](https://www.conf42.com/Python_2023_Anais_DotisGeorgiou_time_series_database_application_architecture).
- Joe Karlsson on [data-intensive applications in Go](https://www.conf42.com/Golang_2022_Joe_Karlsson_dataintensive_applications).

[Watch Anais Dotis-Georgiou's talk](https://www.conf42.com/Golang_2024_Anais_DotisGeorgiou_leveraging_apache_flight)

[Watch the talk on YouTube](https://youtu.be/CgZ_vvhj6LU).

## Watch the talk

[Leveraging the Apache Flight Go Client and InfluxDB](https://www.conf42.com/Golang_2024_Anais_DotisGeorgiou_leveraging_apache_flight) at Conf42 Golang 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

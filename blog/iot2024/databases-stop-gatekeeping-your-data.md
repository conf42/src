# Your database is a gatekeeper. Type III architecture fires it

Conf42 Blog, 2026-12-08. https://www.conf42.com/blog/iot2024/databases-stop-gatekeeping-your-data

In short: Javier Ramirez (QuestDB) at Conf42 Internet of Things (IoT) 2024 on Type III databases that store Parquet, speak Arrow and get data out as fast as in

When was the last time you wished your database used a more proprietary data format? Javier Ramirez, Developer Advocate at QuestDB, opened his Conf42 Internet of Things (IoT) 2024 talk with that question, and the rest of it is the answer: a Type III database stores data in open formats such as Apache Parquet, speaks Apache Arrow on the way out, and gets data out as fast as it lets data in.

He is candid that QuestDB, an open source time series database, used its own binary format for years. The talk is about why they are changing that, with live demos, and why he sees other databases moving the same way.

## Why are databases gatekeepers?

Getting data into a traditional database is easy. Getting all of it out, say to train a machine learning model, means a slow export, moving data between servers and converting formats. "in a way, the database, It's acting as the gatekeeper to your data," Javier Ramirez said at Conf42 Internet of Things (IoT) 2024.

He traces it back to history. Databases were designed when a successful application stored a few million rows in its whole lifetime. IoT systems now produce thousands, sometimes millions, of rows per second. NoSQL answered with fast inserts and simple queries; OLAP answered with big batch analytics, separated storage from compute and invented the data lake. But OLAP formats on object storage were built for immutable, append-only data, which is a poor fit for streams.

## Streaming data is rude

His list of what makes streaming data hard is the part IoT engineers will nod along to. It gets very big and never stops. It bursts and lags. Sensors in factories around the world sit behind networks of different speeds, devices run out of battery, restart and disconnect, so data arrives late and out of order, often after you have already emitted results. Individual points lose value as they age while long-term aggregates stay valuable. And some queries feed alerts where seconds of latency are not acceptable.

That is the niche of what he calls fast databases, with time series databases as the IoT favourite: fast ingestion, fast queries on recent data, downsampling and tiering for the old stuff.

## QuestDB in numbers

The demo box at demo.questdb.io holds 1.6 billion New York taxi trips. An average trip distance across the whole set (2.8 miles) came back in about 200 milliseconds; limited to 2018, about 110 million rows, in 19 milliseconds. QuestDB's time-bucketing extension sampled the same average into 15-day or 22-day intervals in around 140 milliseconds.

Under the hood: columnar storage partitioned by time, a parallel SQL engine with a JIT compiler, almost no indexes, a parallel write-ahead log, and ingestion separated from reads so query load doesn't throttle writes. He mentions up to 5 million events per second on a single instance for the open source version.

## The three parts of a Type III database

Ramirez defines it with three components:

1. **Distributed computing**: storage separated from compute, possibly on object storage such as Amazon S3 or Azure Blob Storage.
2. **Open formats**: Parquet (Iceberg-compatible), compressed, with room for semi-structured data, so other tools can read the storage directly and skip the database.
3. **Egress as fast as ingress**: Apache Arrow as a columnar in-memory format, and ADBC, the Arrow equivalent of JDBC, so clients such as pandas or Polars receive columnar data with zero-copy and no row-by-row deserialisation.

QuestDB's twist is the first mile: the newest partition stays in its fast binary format, older partitions go to Parquet, and anything older still can tier off to object storage. Queries span all three without the user caring where the data lives.

The closing demo made it concrete. Chicago beach water sensor data in QuestDB, queried directly from the Parquet partitions with DuckDB. DuckDB returned slightly fewer rows for one date range than QuestDB, which turned out to be the point: the active September 2023 partition was still binary. Restrict the query to the Parquet partitions and the counts matched exactly at 5,478.

At the time of the talk, the Parquet support was in beta, with general availability planned for the following year.

## Who should watch

Anyone running time series or IoT data who also feeds a data lake or ML pipeline and is tired of nightly exports. Database people will enjoy the history section. It is a QuestDB talk in its demos, but the architecture argument stands on its own.

## Related Conf42 talks

- Anais Dotis-Georgiou on [whether to use a time series database in your architecture](https://www.conf42.com/Python_2023_Anais_DotisGeorgiou_time_series_database_application_architecture) at Conf42 Python 2023.
- Anais Dotis-Georgiou on [the Apache Arrow Flight Python client and InfluxDB](https://www.conf42.com/Python_2024_Anais_DotisGeorgiou_apache_flight_influxdb) at Conf42 Python 2024.
- Tim Spann on [building IoT applications with open source](https://www.conf42.com/Internet_of_Things_IoT_2024_Tim_Spann_opensource_build), also at Conf42 Internet of Things (IoT) 2024.

[Watch Javier Ramirez's talk](https://www.conf42.com/Internet_of_Things_IoT_2024_Javier_Ramirez_database_architecture_traditional)

[Watch the talk on YouTube](https://youtu.be/kCEzpq4MbrE).

## Watch the talk

[Beyond Traditional Databases: Introducing the Type III Architecture](https://www.conf42.com/Internet_of_Things_IoT_2024_Javier_Ramirez_database_architecture_traditional) at Conf42 Internet of Things (IoT) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

# Hudi, Iceberg or Delta Lake? Pick the table format by workload

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/cloud2023/hudi-iceberg-delta-lake-lakehouse-on-aws

In short: Satish Mane and Rajeev Jaiiswal (AWS) at Conf42 Cloud Native 2023 on building a lakehouse on S3 and choosing between Hudi, Iceberg and Delta Lake

A data lake is cheap until a customer invokes their right to be forgotten and you have to find and delete one person's rows across a lake full of Parquet files. At Conf42 Cloud Native 2023, Satish Mane and Rajeev Jaiiswal, Senior Solutions Architects at AWS, laid out how open table formats turn an S3 data lake into a lakehouse with transactions, and how to choose between Apache Hudi, Apache Iceberg and Delta Lake: Hudi for streaming and CDC, Iceberg for schema and partition evolution, Delta Lake if you live in Spark.

It is a two-part architecture talk with an AWS slant: Jaiiswal covers the data lake, Mane the lakehouse and the formats.

## Why a data lake first?

Jaiiswal starts from the legacy setup: an operational database feeding a reporting database and data marts. Its four problems: analytics cycles that take weeks or months, scaling that means buying hardware and licences ahead of time, poor fit for machine learning and ad hoc data science queries, and an inability to keep up with changing business needs.

The data lake answer: keep data in its original form and format, apply structure only when you read it (schema on read), and open it up to many users. On AWS that means Amazon S3 as storage decoupled from compute, the AWS Glue Data Catalog for metadata, and AWS Glue, Amazon EMR and Amazon Athena for processing. He reminds the audience why formats matter: CSV is row storage and human readable, while Parquet is columnar, compresses each column better and suits bulk processing. And the warning that applies to every lake: without a catalog you can't manage data, find it or control access, and without governance you have a swamp.

## Where regular data lakes break

Mane lists the failures that push teams towards a lakehouse:

- **Record-level changes.** Under GDPR and CCPA you must change or delete a customer's data on request, and that is hard in a plain lake.
- **CDC pipelines** and late or erroneous data that needs rewriting.
- **Reprocessing** missing or corrupted data after job failures.
- **No schema enforcement on write**, so low-quality data gets in.
- **Performance**: you need to know the partition layout to avoid full table scans and listing every file.

Open table formats address these with ACID transactions written to a log as a single source of truth, DML, concurrent reads and writes, schema evolution and enforcement, engine neutrality, and time travel for audits, rollbacks after a bad write and reproducible reports.

## Two ways to build a lakehouse on AWS

The ready-made route pairs Amazon Redshift for transactional warehouse work with an S3 data lake, joined through Redshift Spectrum: raw data stays in the lake, processing happens in the warehouse. The do-it-yourself route puts one of the three open table formats directly on S3 and optionally adds Redshift for low-latency OLAP on business-ready data. The comparison table in the slides sums it up: lake and lakehouse cost $, the warehouse $$$, and only the plain lake is rated difficult to operate.

## How the three formats differ under the hood

This is the part worth the watch.

- **Apache Hudi** uses a timeline-based transaction model, offers both MVCC (snapshot isolation between one ingestion writer and many readers) and file-level optimistic concurrency, time travel by commit time, and schema evolution but no partition evolution. Auto file sizing and compaction avoid small files; its default index maps record keys to file groups, so use monotonically increasing keys (a timestamp prefix) for range pruning.
- **Apache Iceberg** "follows snapshot based transaction model", Satish Mane said at Conf42 Cloud Native 2023: every change writes a new metadata file and commits with an atomic pointer swap, retrying if the base snapshot moved. Time travel works by snapshot ID or timestamp. Expiring old snapshots and compacting files are manual Spark jobs. Column value ranges and partition fields let queries skip files.
- **Delta Lake** logs operations in JSON, checkpoints into Parquet every ten commits, uses optimistic concurrency and time travel by timestamp or version. It is copy-on-write with no compaction, so you run `VACUUM` and `OPTIMIZE` yourself; Z-ordering colocates data-skipping statistics.

On AWS integration at the time: Athena had read-write support for Iceberg but read-only for Hudi and Delta Lake, Redshift Spectrum could read Hudi and Delta Lake, and EMR and Glue could read and write all three, with AWS Lake Formation permissions on some combinations.

## So which one?

Hudi for streaming, IoT and CDC, thanks to its indexes, auto file sizing and the bundled DeltaStreamer ingestion tool. Iceberg when schema and partition evolution matter: hidden partitioning means queries don't need the exact partition key, and you can change the partition column and it simply starts writing to new partitions. Delta Lake when your platform is built around Spark, since it keeps table state in its log and checkpoints rather than a central metastore.

## Who should watch

Data engineers on AWS deciding on a table format, and anyone who has been asked to make an S3 lake GDPR-compliant. Expect architecture and comparisons, not a demo.

## Related Conf42 talks

- Jorge Loaiciga-Rodriguez on [DataOps lakehouse challenges](https://www.conf42.com/DevOps_2025_Jorge_LoaicigaRodriguez_dataops_lakehouse_challenges) at Conf42 DevOps 2025.
- Karin Wolok and Tim Spann on [NiFi, Kafka, RisingWave and Iceberg](https://www.conf42.com/Python_2024_Karin_Wolok_Tim_Spann_nifi__kafka_risingwave_iceberg_llm).
- Mary Grygleski on [change data capture with Apache Pulsar](https://www.conf42.com/Cloud_Native_2023_Mary_Grygleski_eventdriven_data_capture_pattern_apache_pulsar), also at Conf42 Cloud Native 2023.

[Watch Satish Mane and Rajeev Jaiiswal's talk](https://www.conf42.com/Cloud_Native_2023_Satish_Mane_Rajeev_Jaiiswal_build_open_format_data_lakehouse)

[Watch the talk on YouTube](https://youtu.be/znNHrHKKmXE).

## Watch the talk

[Build cloud native open format data lakehouse](https://www.conf42.com/Cloud_Native_2023_Satish_Mane_Rajeev_Jaiiswal_build_open_format_data_lakehouse) at Conf42 Cloud Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

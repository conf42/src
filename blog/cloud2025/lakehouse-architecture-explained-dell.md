# What a data lakehouse fixes, layer by layer

Conf42 Blog, 2026-12-05. https://www.conf42.com/blog/cloud2025/lakehouse-architecture-explained-dell

In short: Siddhartha Parimi of Dell Technologies at Conf42 Cloud Native 2025 on lakehouses with Iceberg, Delta Lake and Spark, ACID tables and schema evolution.

A data lake without governance becomes a data swamp, and a warehouse without flexibility becomes a bottleneck. At Conf42 Cloud Native 2025, Siddhartha Parimi of Dell Technologies explained how the lakehouse architecture combines the two: open table formats such as Apache Iceberg and Delta Lake on cheap object storage, a metadata layer for schema and catalogue, and Apache Spark and SQL engines on top.

It is an explainer, clear and well-paced, aimed at engineers and data leads who need to understand why lakehouses are being adopted and what each layer does. There are no live demos.

## Two architectures, two failure modes

Siddhartha frames the problem with a retailer handling structured purchase records, semi-structured web logs and unstructured customer reviews. A traditional warehouse forces the data into a rigid schema before analysis, which delays insight and adds cost, and struggles with semi-structured and unstructured formats. A data lake takes everything raw and cheap, but without governance it becomes unmanageable and hard to query. Legacy systems on top of that slow down as volumes grow.

His library analogy is a good one to borrow: the lake is a warehouse full of unsorted books, the warehouse is a tidy reading room with limited shelves, and the lakehouse aims to be the whole library, catalogued.

## Four layers that make it work

- **Storage:** open formats, Apache Iceberg and Delta Lake, over scalable storage.
- **Metadata:** schema evolution, indexing and cataloguing, so data can be found and queried.
- **Processing:** Apache Spark and SQL engines for both batch and real-time work.
- **Governance and security:** role-based access, encryption and audit logging.

The point of the combination: lake economics and support for every data type, with warehouse properties such as performance, schema enforcement and ACID guarantees.

## ACID is the feature that matters

The section worth the price of admission is on transactions. Plain data lakes do not guarantee consistency; lakehouse table formats add atomicity, consistency, isolation and durability. His example is an e-commerce system processing many orders per second, where ACID guarantees mean a failure does not lose or duplicate orders. Schema evolution gets the same treatment: plan, implement without downtime, validate compatibility, monitor. That is how new data sources arrive without breaking existing pipelines.

## In-place processing beats copying data around

He also argues that lakehouses shrink the ETL tax: ingest directly from sources, transform in place with SQL and Python, and make data available to analytics immediately. One example he gives is a healthcare company whose patient-data processing went from 24 hours to 30 minutes after removing redundant ETL steps. He cites cost reductions of up to 30% and much faster queries from indexing and caching, presented as typical results rather than a Dell benchmark.

## Who should watch

Data engineers and architects weighing a move from a classic warehouse or a sprawling lake, and managers who need the concepts before a platform decision. If you already run Iceberg in production, this will be familiar ground.

## Related Conf42 talks

- [Satish Mane (AWS) on building a cloud-native open format data lakehouse](https://www.conf42.com/Cloud_Native_2023_Satish_Mane_Rajeev_Jaiiswal_build_open_format_data_lakehouse) at Conf42 Cloud Native 2023.
- [Jorge Loaiciga-Rodriguez (Perelyn) on bringing DataOps to the lakehouse](https://www.conf42.com/DevOps_2025_Jorge_LoaicigaRodriguez_dataops_lakehouse_challenges) at Conf42 DevOps 2025.
- [Richa Solanki (Ally Bank) on lakehouse architecture at scale](https://www.conf42.com/Prompt_Engineering_2025_Richa_Solanki_data_lakehouse_enterprise) at Conf42 Prompt Engineering 2025.

[Watch Siddhartha Parimi's talk](https://www.conf42.com/Cloud_Native_2025_Siddhartha_Parimi_data_silos_unification), part of [Conf42 Cloud Native 2025](https://www.conf42.com/cloud2025).

[Watch the talk on YouTube](https://youtu.be/Y6CDlq89kbM).

## Watch the talk

[Breaking Data Silos: How Lakehouse Architectures Are Transforming Exabyte-Scale Enterprise Data Management](https://www.conf42.com/Cloud_Native_2025_Siddhartha_Parimi_data_silos_unification) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

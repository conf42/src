# Multi-hop data pipelines and the three ways they break at scale

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/golang2025/multi-hop-data-pipelines-design-and-scaling

In short: Hardik R Patel of PayPal at Conf42 Golang 2025 on multi-hop pipelines, from Kafka and Flink to fixing data skew, state and back pressure.

Every big data pipeline hits the same three walls eventually: one partition gets all the data, state stops you scaling out, and a fast producer drowns a slow consumer. At [Conf42 Golang 2025](https://www.conf42.com/golang2025), [Hardik R Patel](https://www.conf42.com/Golang_2025_Hardik_R_Patel_data_pipelines_analytics) of PayPal, with around 20 years in tech across Yahoo, Symantec, Groupon and PayPal, laid out how multi-hop pipelines are structured and how to get past each of those walls.

It's a compact, well-organised overview of real-time pipeline design. Despite the title, the talk itself stays language-agnostic; it's about architecture and tools, not Go code.

## Four hops, each with one job

Patel breaks a typical pipeline into stages:

1. **Extraction**: pull structured, semi-structured and unstructured data from many sources. The priorities are resilient connectors and data quality checks, so bad data never enters the pipeline.
2. **Transformation**: cleanse, normalise and enrich so later stages process faster and the overall data lag stays low.
3. **Analysis**: complex event processing and ML to extract insights in near real time.
4. **Action and storage**: trigger automated responses to key events and persist results with an efficient storage footprint.

Putting the quality gate at the first hop is the decision that saves the most pain. Garbage that gets past extraction gets enriched, analysed and stored, which is to say, it gets expensive.

## Design principles and the usual tools

The principles are parallelism through partitioned workloads, elastic horizontal and vertical scaling, fault tolerance with automated recovery, and throughput optimisation through less serialisation overhead and smarter partitioning. The tool tour names Apache Kafka for messaging with partitioning and replication, Spark for distributed processing with SQL and ML support, AWS Lambda for elastic pay-per-use compute, and Apache Flink for exactly-once semantics, event-time processing and windowing.

On performance he lists caching hot data, partitioning for parallelism, load balancing, right-sizing CPU, memory and network per workload, and columnar or binary formats to cut I/O.

## The three scaling walls and how to climb them

This is the most useful part:

- **Data skew**: uneven distribution creates hot nodes and idle ones. The fix is adaptive partitioning with real-time workload monitoring and dynamic rebalancing.
- **State management**: stateful operations limit horizontal scaling. Use fault-tolerant distributed state stores with tiered caching and configurable eviction.
- **Back pressure**: a fast producer overwhelms a slow consumer, causing instability or data loss. Add intelligent rate limiting, priority-based buffer queues and adaptive throttling.

## Watch every hop

He closes on observability: metrics for end-to-end latency and per-stage throughput, logs for error trends and faster root cause analysis, and distributed tracing to correlate behaviour across nodes. His final takeaway is to tie every pipeline to a business outcome, since a pipeline nobody needs is the cheapest one to optimise.

## Who should watch

Engineers designing or inheriting a streaming pipeline who want a clear vocabulary for its stages and failure modes. If you want Go-specific implementation, pair it with one of the Go talks below.

## Related Conf42 talks

- [Go Concurrency powering a Gigabyte scale real-world data pipeline](https://www.conf42.com/Golang_2024_Chinmay_Naik_concurrency_gigabyte_realworld) by Chinmay Naik at Conf42 Golang 2024, the Go implementation side.
- [Leveraging the Apache Flight Go Client and InfluxDB](https://www.conf42.com/Golang_2024_Anais_DotisGeorgiou_leveraging_apache_flight) by Anais Dotis-Georgiou at Conf42 Golang 2024, on columnar data transfer from Go.
- [Cloud-Native Analytics: Transforming Big Data into Real-Time Product Insights](https://www.conf42.com/Cloud_Native_2025_Nimit_Bhardwaj_big_data_analytics_realtime_insights) by Nimit Bhardwaj at Conf42 Cloud Native 2025.

[Watch Hardik R Patel's talk](https://www.conf42.com/Golang_2025_Hardik_R_Patel_data_pipelines_analytics) or the [YouTube recording](https://youtu.be/d_Ly6fXtApk).

## Watch the talk

[Designing High-Performance Multi-Hop Data Pipelines for Real-Time Analytics with Golang](https://www.conf42.com/Golang_2025_Hardik_R_Patel_data_pipelines_analytics) at Conf42 Golang 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

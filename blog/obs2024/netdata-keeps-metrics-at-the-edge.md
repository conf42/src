# Netdata's bet - keep every per-second metric at the edge

Conf42 Blog, 2026-12-13. https://www.conf42.com/blog/obs2024/netdata-keeps-metrics-at-the-edge

In short: Costa Tsaousis (Netdata) at Conf42 Observability 2024 on a distributed design that collects everything per second and queries it where it lives

Most monitoring stacks get expensive for one reason: everything flows to one central database, so you end up sampling less often and collecting fewer things to keep it alive. At Conf42 Observability 2024, Costa Tsaousis, founder and CEO of Netdata, explains the opposite design: collect every metric, every second, store it on the node that produced it, and fan the queries out at read time.

It is the founder telling the story of his own open-source project, so expect Netdata front and centre, along with the engineering reasons behind each choice.

## Why does a central database force low fidelity?

Costa breaks fidelity into granularity (how often you sample) and cardinality (how many sources you collect). Low on both and you get an abstract, blurry view. A centralised design has to cut both to scale and to control cost, and it stays expensive anyway. His comparison: Netdata collects around 3,000 metrics per second on an empty VM, where a typical setup takes about 100 metrics every 15 seconds, which works out to roughly 450 times more data.

He also argues with four common practices: monitor only what you understand (no, monitor everything), sample every 10 to 60 seconds (not enough on virtualised infrastructure, and per-second data makes correlations obvious), build dashboards in advance (data has infinite correlations, so dashboards should be generated and explorable), and ML can't help observability (it can, if every time series gets its own model).

## What does a single agent actually cost?

On a fresh cloud VM with nothing else installed, the agent comes up with more than 150 charts, more than 2,000 unique time series, more than 50 alerts, a systemd logs explorer, a network connections explorer and unsupervised anomaly detection on every metric. Two years of retention fit in 3 GB of disk, at about 1% of one CPU core and 120 MB of RAM, with disk I/O close to zero. The custom time-series database stores half a byte per sample on its high-resolution tier.

Fan-out queries are faster, not slower, because a thousand servers each answer a tiny query. Bandwidth isn't the worry either, since streaming collected data dominates and query traffic is small by comparison. As Costa put it at Conf42 Observability 2024, "most of the time most of the data are never queried."

Need centralisation for ephemeral nodes or a sensitive database server? The same agent acts as a parent: children stream to it, replication backfills gaps after a broken connection, and Netdata Cloud stitches parents and agents into one view without storing the metrics itself. In their stress test, a Netdata parent beat Prometheus with a third less CPU, half the memory and 10% less bandwidth. He also cites a December 2023 University of Amsterdam study that rated Netdata the most efficient agent for Docker systems.

## Dashboards without a query language

Automatic dashboards work because infrastructures share components: the same databases, web servers, disks and network interfaces. Netdata describes metrics with its NIDL model (nodes, instances, dimensions, labels), so every metric gets a chart and alerts attach to component types (all disks, all web servers) without hand work.

Costa calls the query language the biggest problem of monitoring tools, because it turns every new view into a development task. Each Netdata chart instead carries point-and-click controls: per-node, per-application and per-label breakdowns with their volume share, anomaly rate and min/avg/max, plus on-the-fly grouping. Gaps are shown on purpose. Netdata runs at the lowest priority, so a missing per-second sample means the box was too overloaded to collect it.

## 18 models per metric

Each time series gets 18 ML models trained on its own history, and a sample is flagged only if all 18 agree it's anomalous. The anomaly bit is stored next to the value, so you can query anomaly rates of the past. On top sits a scoring engine: highlight a spike or a dip, and it ranks every metric on every server by anomaly rate or rate of change in that window. The host anomaly rate, the share of a node's metrics that are anomalous at the same moment, shows anomalies arriving in clusters across nodes.

## Logs stay in systemd-journald

For logs Netdata uses the same edge approach: leave them in the systemd journal, which indexes every field and value without splitting words, a middle ground between Loki's few labels and Elasticsearch's full-text index. Netdata samples a million or more entries for its field statistics and contributed patches to systemd that made journal queries 14 times faster. For apps that write plain files, log2journal parses text, JSON or logfmt with regular expressions and feeds it via systemd-cat-native, on Linux, FreeBSD, macOS and Windows.

The last piece is functions: plugins expose live data, such as PostgreSQL's running slow queries, routed to whichever browser asked. Netdata stays open source and earns through Netdata Cloud.

## Who should watch

Anyone paying for a central metrics store who suspects they are sampling too little, and anyone curious how per-metric anomaly detection runs on a tiny CPU budget. Bonus: the microphone died five minutes from the end, so Costa recorded the finale from a Greek island on his way to a wedding.

## Related Conf42 talks

- Roman Khavronenko on [measuring PromQL and MetricsQL complexity](https://www.conf42.com/Observability_2024_Roman_Khavronenko_measure_promql_metricsql) at the same event.
- Steve Flanders and Curtis Robert on [mastering OpenTelemetry Collector configuration](https://www.conf42.com/Observability_2024_Steve_Flanders_Curtis_Robert_mastering_collector_configuration).
- Michael Levan on [Kubernetes monitoring and observability](https://www.conf42.com/Observability_2024_Michael_Levan_kubernetes_monitoring_observability).

[Watch Costa Tsaousis's talk](https://www.conf42.com/Observability_2024_Costa_Tsaousis_distributed_pipeline_challenges)

[Watch the talk on YouTube](https://youtu.be/6mvPvqvLUYw).

## Watch the talk

[Netdata: Open Source, Distributed Observability Pipeline - Journey and Challenges](https://www.conf42.com/Observability_2024_Costa_Tsaousis_distributed_pipeline_challenges) at Conf42 Observability 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

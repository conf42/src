# A working monitoring stack in about 100 lines with ClickHouse and Grafana

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/devsecops2023/diy-monitoring-clickhouse-grafana

In short: Robert Hodges (Altinity) at Conf42 DevSecOps 2023 on building cheap DIY monitoring from vmstat, ClickHouse and Grafana in about 100 lines of code

You don't need a monitoring vendor to watch your hosts; you need a collector, an analytic database and a dashboard. Robert Hodges, CEO of Altinity, built exactly that live at Conf42 DevSecOps 2023: vmstat output turned into JSON, loaded into ClickHouse, charted in Grafana, about 100 lines of code in total. Then he hammered his own machines until the collector stopped reporting.

Honest scope: Altinity is a ClickHouse service provider, so the database choice is no surprise. The pattern, and the reasons ClickHouse fits time-series data, are worth knowing either way.

## Why build your own?

Monitoring exists to answer questions. Why are users seeing performance problems? When did it start? How many users are affected? Which service is at fault? Those need history, not a terminal running vmstat until the numbers blur. Off-the-shelf observability products can do it, but they can be costly, your needs may be specialised, or monitoring may be your business and you want to own the stack and the data.

The design has three parts: something to collect and ingest the data, an analytic database to hold it and answer fast, and a visualisation layer.

## Why ClickHouse for monitoring data?

Hodges compares the open source options: OpenSearch for full-text search over unstructured logs, Presto for federated queries over data lakes, and ClickHouse for real-time analytics, meaning answers almost instantly on very large data. His reasons:

- It is a SQL database with something like MySQL's simplicity, Apache 2.0 licensed, and it runs anywhere from a phone to clusters of hundreds of servers.
- Columns are stored separately as sorted, compressed arrays. "Particularly in observability cases, we can often get compression levels of 90 or even 95% on data," Robert Hodges said at Conf42 DevSecOps 2023.
- Vectorised query execution uses SIMD instructions and fits CPU caches well, with parallel queries across shards and replicas.
- Dozens of input formats (CSV, JSONEachRow, Protobuf, Parquet), so your collector's output is probably readable as is.
- Strong time support: DateTime and DateTime64 down to nanoseconds, plus functions to round timestamps to the hour or year.

Grafana is the natural partner: built for time series, easy to install, many data sources and panel plugins, good zoom in and out, and open source under AGPL 3.0.

## How does the pipeline work?

Four steps, each small:

1. **Collect.** A Python script of about 14 lines runs vmstat at one-second intervals and emits each sample as a JSON document with a timestamp, the host and the measurements, such as 98% idle.
2. **Model.** A ClickHouse table with timestamp, day and host as dimensions and the vmstat values as measurements, using the MergeTree engine, partitioned by day and ordered by host then timestamp. That sort order keeps neighbouring rows similar, which is why they compress so well.
3. **Load.** An INSERT in JSONEachRow format, posted with curl in about two lines, or a small Python loader.
4. **Show.** A Grafana dashboard with CPU, detailed CPU breakdown and memory panels, and a host selector. He uses Altinity's ClickHouse plugin for Grafana, which he says has around 12 million downloads.

The bonus is full SQL over your own data. His example query lists hosts that ran above 25% load for at least a minute in the last 24 hours, and counts those minutes.

## The demo: beating up the hosts

The live part runs on two machines in his home office. He zooms Grafana into a short window, then runs sysbench to load the CPUs, followed by stress with first four and then eight memory-hungry workers. ("You have to love any performance test program that calls its workers hogs.") CPU pegs at 100%, memory climbs, and then gaps appear in the charts: the machine is so loaded that the collector can't produce data. That gap is a monitoring lesson of its own.

The code, dashboard and loaders are published in Altinity's clickhouse-sql-examples repository, in the open source monitoring directory.

## Who should watch?

Engineers who want observability data they fully control, and anyone curious why column stores keep turning up under monitoring products. Hodges is clear that a production version also needs configuration management and operating ClickHouse and Grafana themselves; on Kubernetes he points to the Altinity operator for ClickHouse.

## Related Conf42 talks

- Siddhartha Khare on [OpenTelemetry's path to observability's future](https://www.conf42.com/DevSecOps_2023_Siddhartha_Khare_opentelemetry_path_observability), also at Conf42 DevSecOps 2023.
- Roni Dover on [OpenTelemetry from code to prod](https://www.conf42.com/DevSecOps_2023_Roni_Dover_opentelemetry_code_prod), same event.
- Karamveer Kaur Sangha on [platform engineering with GitHub Actions and Prometheus](https://www.conf42.com/DevOps_2024_Karamveer_Kaur_Sangha_platform_engineering_github_actions_prometheus) at Conf42 DevOps 2024.

[Watch Robert Hodges's talk](https://www.conf42.com/DevSecOps_2023_Robert_Hodges_monitoring_open_source_analytics_visualization)

[Watch the talk on YouTube](https://youtu.be/ItF7-ksHpJM).

## Watch the talk

[Fast, Cheap, DIY Monitoring with Open Source Analytics and Visualization](https://www.conf42.com/DevSecOps_2023_Robert_Hodges_monitoring_open_source_analytics_visualization) at Conf42 DevSecOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

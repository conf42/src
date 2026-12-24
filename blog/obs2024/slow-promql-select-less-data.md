# Your PromQL query is slow because it reads 16 million samples

Conf42 Blog, 2026-12-13. https://www.conf42.com/blog/obs2024/slow-promql-select-less-data

In short: Roman Khavronenko (VictoriaMetrics) at Conf42 Observability 2024 on measuring PromQL and MetricsQL query cost by series and samples, then cutting it

Two PromQL queries that differ only in their metric name: one returns in 3.5 seconds, the other in 50 milliseconds. At Conf42 Observability 2024, Roman Khavronenko, co-founder of VictoriaMetrics, explains the gap with two numbers you can measure yourself, series selected and samples selected, and turns that into a short list of fixes for Prometheus and VictoriaMetrics alike. The one-line version, as he said at Conf42 Observability 2024: "selecting less data is the most effective way to optimize the query performance."

PromQL and MetricsQL share the same syntax, so the first half applies to any Prometheus user. The second half shows what VictoriaMetrics adds on top.

## Why SQL tuning tricks don't transfer

Roman asks ChatGPT how to speed up a `SELECT *` and gets the usual list: indexes (but not too many), select only the columns you need, filter early, rethink the schema, partition by time. In a time-series database almost none of that is yours to change. The data model is fixed (metric name plus labels identify a series, values and timestamps live in separate compressed columns), indexes are created automatically and blocks are already partitioned by time. The one lever you hold is filtering.

## How do you measure a query's cost?

Count the series with `count(last_over_time(<selector>[5m]))` and the samples with `sum(count_over_time(<selector>[5m]))`, using the query's range for range queries. Applied to his opening pair: the slow query selects about 1,000 series and 16 million samples, the fast one a single series and 17,000 samples. No mystery left.

There's a catch for Grafana users: selected samples are not processed samples. A range query runs the expression once per step. `max_over_time(...[1h])` over a one-hour range at a one-second step is evaluated 3,600 times, each time over an hour of data. Raise the step to 30 minutes and the same panel becomes cheap.

## Which functions cost the most?

From cheapest to most expensive: label manipulation (`label_replace`, `label_join`), transforms (`abs`, `round`), aggregations (`sum`, `avg`, `max`), and rollups that look back over a window (`rate`, `increase`, `min_over_time`). Rate and increase are probably on most of your dashboards. Then, in a size of their own, subqueries: the inner query runs many times and feeds the outer one, and they are hard to read too. His advice is blunt: "If you want queries to be fast, don't use subqueries."

## Four fixes for Prometheus

- **Caching front ends.** Prometheus has no built-in query cache, so put a reverse proxy such as Promxy or the Thanos query frontend in front. Re-running a range query 30 minutes later reuses the cached points and fetches only the new ones.
- **Filter pushdown.** Dividing a filtered expression by an unfiltered one makes Prometheus select everything in the denominator before throwing most of it away. Repeat the filter on both sides: in his example, 3 seconds became 70 milliseconds with the same result.
- **Recording rules.** Precompute dashboard queries. The cost is constant evaluation load on the database, extra series to store, and rules nobody remembers to update when the metric changes.
- **Sane steps and windows.** Not too small a step, not too long a lookbehind.

## What does VictoriaMetrics add?

The VictoriaMetrics-specific part is a set of tools aimed at the same problem. A cardinality explorer in the UI lists the metric names, labels and label values with the most series, so you can decide whether that expensive metric is worth keeping. It also works against a Prometheus URL. Query tracing works like PostgreSQL's EXPLAIN ANALYZE: a tree of every execution stage with timings, series and samples selected (his example: 500 series and 66,000 samples), memory used, and how much came from cache. Caching of range and instant queries is built in, and filter pushdown happens automatically and shows up in the trace.

Instead of recording rules there is stream aggregation in vmagent: aggregate before the data reaches the database and optionally drop the raw samples, which can cut storage and load many times over. vmagent can sit in front of Prometheus or any other remote-write target.

## Who should watch

Anyone whose Grafana dashboard takes a minute to load mid-incident, and anyone writing alert rules with subqueries. The `count` and `count_over_time` checks are worth adopting before you change a single query.

## Related Conf42 talks

- Costa Tsaousis on [Netdata's distributed observability pipeline](https://www.conf42.com/Observability_2024_Costa_Tsaousis_distributed_pipeline_challenges) at the same event.
- Samuel Arogbonlo on [logs and metrics with Prometheus](https://www.conf42.com/Site_Reliability_Engineering_2022_Samuel_Arogbonlo_logmetrics_prometheus) at Conf42 SRE 2022.
- Michael Levan on [Kubernetes monitoring and observability](https://www.conf42.com/Observability_2024_Michael_Levan_kubernetes_monitoring_observability).

[Watch Roman Khavronenko's talk](https://www.conf42.com/Observability_2024_Roman_Khavronenko_measure_promql_metricsql)

[Watch the talk on YouTube](https://youtu.be/lDyxBqoC_ww).

## Watch the talk

[How to Measure PromQL / MetricsQL Expression Complexity](https://www.conf42.com/Observability_2024_Roman_Khavronenko_measure_promql_metricsql) at Conf42 Observability 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

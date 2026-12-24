# Treat your metrics like Terraform treats your infrastructure

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/sre2022/openmetrics-exporter-observability-as-code

In short: Piyush Verma (last9.io) at Conf42 Site Reliability Engineering 2022 on openmetrics-exporter, observability as code in HCL instead of one exporter per source

Every new thing you want to observe usually means another exporter binary, and another binary that can quietly die. At Conf42 Site Reliability Engineering 2022, Piyush Verma, Founder and CTO of last9.io, presented openmetrics-exporter (OME), a framework born at Last9 that turns metric collection into declarative HCL files: pick the metrics you care about, correlate sources, and emit them in OpenMetrics format for any Prometheus-compatible agent to ship.

It is a talk about his company's open source tool, and it says so. The interesting part is the argument behind it.

## Are you paying to store metrics nobody reads?

Verma opens with `go_gc_duration_seconds`, the metric every Go exporter emits and almost nobody alerts on. Multiply that by every exporter you run and the store fills with free, unused data. "40% of your metrics might not even be accessed ever," he said at Conf42 Site Reliability Engineering 2022, a figure he attributes to what Last9 observed across its customers. The symptom everyone recognises: the dashboards are getting slower.

The EKS example makes the duplication concrete. CloudWatch reports on the cluster, kube-state-metrics and cAdvisor report on the same cluster to Prometheus, and someone correlates the two by eye in Grafana. Meanwhile the CloudWatch-scraping exporter raises the AWS bill on every pull, and you may not know if it is lagging or has crashed.

His summary of the problem: sources keep changing, there is no correlation between them, metrics explode, and every new source needs a new exporter.

## Declare, plan, dispatch

The workflow borrows from Terraform on purpose. You declare a scraper with a source and its gauges, counters and histograms, each carrying a source-specific query and dynamic labels. A resources block lets one file run across every load balancer you have. You run a plan locally, then dispatch, and OME serves the selected metrics on an `/openmetrics` endpoint for Prometheus agent, Grafana Agent or vmagent to carry away.

Correlation happens in the same file. Throughput can come from CloudWatch and latency from a PromQL query, emitted under the same label set; if the scrape fails, both fail together. Two scraper properties handle sources whose values change after the fact: lookback re-reads a past window and re-emits corrected values with their original timestamps, and lag holds a pipeline until the data has settled. Most exporters stamp data with the scrape time; OME keeps the source timestamp.

For a faster feedback loop, every run can generate a Grafana dashboard from the file, so you check that you did not use an average where you meant a max before shipping. Scrapers can become modules, referenced by remote URL and reused, with a public catalogue of curated metric sets. Sources include Prometheus, Google Stackdriver, Amazon CloudWatch, Redshift and other SQL databases.

## Why HCL and not YAML?

The slide's punchline: YAML gives you job security, HCL lets you concentrate. The real reason is that HCL has expressions - joins, splits, format strings, conditionals - so small transformations live in config rather than in a fork of someone's exporter. It also fits existing editors and GitOps pipelines, as with Terraform, Consul and Nomad.

On performance, Verma quotes a single machine with about six cores and 6 GB of RAM running 500 scrapers and emitting three to four million data points.

## Who should watch

SREs whose Prometheus bill or dashboard load times are growing faster than their system, and anyone running a zoo of single-purpose exporters. Expect a tool tour rather than a vendor-neutral survey.

## Related Conf42 talks

- Aliaksandr Valialkin on [the metrics Kubernetes monitoring collects and never uses](https://www.conf42.com/Site_Reliability_Engineering_2022_Aliaksandr_Valialkin_kubernetes_monitoring), also at SRE 2022.
- Abhijeet Mishra, Verma's Last9 colleague, on [smoke detectors for production systems](https://www.conf42.com/Site_Reliability_Engineering_2022_Abhijeet_Mishra_smoke_detectors_large_scale_production_systems).
- Samuel Arogbonlo on [exposing log metrics to Prometheus](https://www.conf42.com/Site_Reliability_Engineering_2022_Samuel_Arogbonlo_logmetrics_prometheus).

[Watch Piyush Verma's talk](https://www.conf42.com/Site_Reliability_Engineering_2022_Piyush_Verma_openmetrics_exporter)

[Watch the talk on YouTube](https://youtu.be/5lrjegQCZUw).

## Watch the talk

[Building Openmetrics Exporter](https://www.conf42.com/Site_Reliability_Engineering_2022_Piyush_Verma_openmetrics_exporter) at Conf42 Site Reliability Engineering 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

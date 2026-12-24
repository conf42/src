# Kubernetes ships 1,277 metric names per node and dashboards use 307

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/sre2022/kubernetes-metrics-nobody-uses

In short: Aliaksandr Valialkin (VictoriaMetrics) at Conf42 Site Reliability Engineering 2022 on why Kubernetes monitoring is hard - metric bloat, churn, no standard

Kubernetes monitoring is hard mostly because Kubernetes exports far more than anyone looks at. At Conf42 Site Reliability Engineering 2022, Aliaksandr Valialkin, Founder and CTO of VictoriaMetrics (and author of the Go libraries fasthttp, fastcache and quicktemplate), measured the bloat, explained why pod churn hurts every time series database, and asked the community to agree on a lighter standard.

He is a database vendor talking about a problem his database exists to solve, and he is candid that VictoriaMetrics' own exporter has the same disease.

## How many metrics does a cluster really emit?

The numbers grow by the release. Unique metric names exposed by Kubernetes components grew about 3.4x, from roughly 150 in Kubernetes 1.10 in 2018 to more than 500 in 1.24. node_exporter grew 4.5x over five years. On Kubernetes 1.24 every node exports at least 2,459 series before you count a single application metric, and across the clusters VictoriaMetrics could get data from, the realistic average was around 4,000 per node.

Layers explain why: hardware, VM, pod, container, application, each wanting its own observability. Deploy one container with three replicas and cAdvisor alone adds 629 new series. The application's own metrics come on top.

## Why does pod churn hurt so much?

Churn is old series being replaced by new ones, and monitoring systems hate it because it costs memory and CPU. Kubernetes generates it in two ways: every deployment (even changing an image tag) and every horizontal pod autoscaling event creates new pod names, and therefore a fresh set of series. The new series per event scale with container metrics plus application metrics, multiplied by replicas and by deployments.

Prometheus 2.0 was redesigned largely to cope with this, Valialkin notes, and churn and cardinality are still not solved there or anywhere else. VictoriaMetrics itself started as a fix for Prometheus 1.x cardinality problems and uses a per-day inverted index against churn.

## Do we need all these metrics?

There is no easy answer, he admits: no, because rules and dashboards touch only a fraction; yes, because you might need one later. Grafana's Mimirtool settles it empirically by scanning alerting rules, recording rules and dashboard queries, then generating an allowlist; Grafana's own example cut a small cluster from 40,000 active series to 8,000. In kube-prometheus-stack, one node exposes 1,277 unique metric names, and 307 of them are used in rules and Grafana dashboards. About a quarter.

He points the finger at his own project too: VictoriaMetrics' exported metric names grew about 3x in four years, and only around 30% are used by its own dashboards and rules.

## Why is there no standard?

"Unfortunately, there is no established standards for metrics at the moment," Valialkin said at Conf42 Site Reliability Engineering 2022. Google's four golden signals, Brendan Gregg's USE method and Weaveworks' RED method compete, so nobody follows one, metrics drift over time, and most community Kubernetes dashboards on grafana.com are out of date. Microservices pile on: per-instance metrics, correlation across services, network monitoring, noisy neighbours and a service mesh layer that also needs watching.

His fix list: fewer exposed metrics, fewer histograms (the biggest cardinality offender), fewer per-metric labels (does every metric need every pod-level label?), less churn from HPA and deployments, and a community standard for Kubernetes monitoring.

## Who should watch

Anyone paying for a Prometheus-compatible backend by the series, and platform teams wondering why the monitoring stack costs more than the cluster it watches.

## Related Conf42 talks

- Piyush Verma on [picking only the metrics you need](https://www.conf42.com/Site_Reliability_Engineering_2022_Piyush_Verma_openmetrics_exporter), also at SRE 2022.
- Michael Levan on [Kubernetes monitoring and observability](https://www.conf42.com/Observability_2024_Michael_Levan_kubernetes_monitoring_observability) at Conf42 Observability 2024.
- Dotan Horovits on [the state of DevOps and observability in 2022](https://www.conf42.com/Site_Reliability_Engineering_2022_Dotan_Horovits_devops_observability_in_2022).

[Watch Aliaksandr Valialkin's talk](https://www.conf42.com/Site_Reliability_Engineering_2022_Aliaksandr_Valialkin_kubernetes_monitoring)

[Watch the talk on YouTube](https://youtu.be/YvDKNpvom90).

## Watch the talk

[Kubernetes monitoring - why it is difficult and how to improve it](https://www.conf42.com/Site_Reliability_Engineering_2022_Aliaksandr_Valialkin_kubernetes_monitoring) at Conf42 Site Reliability Engineering 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

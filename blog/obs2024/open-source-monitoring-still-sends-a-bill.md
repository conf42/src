# Open source Kubernetes monitoring still sends you a bill

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/obs2024/open-source-monitoring-still-sends-a-bill

In short: Michael Levan at Conf42 Observability 2024 installs kube-prometheus and Datadog on EKS, and argues open source monitoring is never actually free

Every team picking a Kubernetes monitoring stack ends up having the same argument: run it yourself for free, or pay a vendor. At Conf42 Observability 2024, Michael Levan, trainer, consultant and content creator, settles it with a demo of both on the same EKS cluster and one blunt point: the free option has a bill too, it just arrives as salaries and nodes.

It is a short, hands-on session. No architecture diagrams, mostly a terminal, Helm and two browser tabs.

## What counts as monitoring and what counts as observability?

Levan draws the line quickly. Monitoring is graphs, alerting and "seeing everything on a screen". Observability, in his framing, is "more around the idea of taking action". Then he gets to the part he cares about: two realms, homegrown open source and enterprise SaaS, installed side by side so you can judge the difference yourself.

## Why install kube-prometheus instead of Prometheus and Grafana?

The first half runs on an EKS cluster, though he notes the steps are close to identical on AKS, GKE or on-prem. Everything goes in through Helm, because he would rather manage one chart than a pile of separate Kubernetes manifests.

The choice of kube-prometheus over a plain Prometheus plus Grafana install is about dashboards. Install the two separately and you start with an empty Grafana. Install kube-prometheus and you get a set of Kubernetes dashboards out of the box: API server, compute resources, CPU, memory. He port-forwards to Grafana, logs in with the chart's default admin credentials (change those before anyone else finds them) and then imports a community Argo CD dashboard by its ID in a few clicks. His advice on custom dashboards: "don't reinvent the wheel if you don't have to."

He is also clear about the gap. kube-prometheus gives you the monitoring piece. For the full logs, traces and metrics picture you add Tempo for traces and Loki for logs on top of Prometheus.

## Where does the cost hide in a self-hosted stack?

This is the sharpest part of the talk. The open source stack costs nothing to download, and Levan immediately takes that back: you pay for the engineers who run it and for the infrastructure it runs on. He puts it in startup terms, too. If everyone is already working 13 hours a day, adding another tool to babysit may not be the smart move, or it might be, depending on how the team is set up.

## What does the Datadog side look like?

The second half installs Datadog on the same cluster. Create an API key, export it with the cluster name, add the Datadog Helm chart and run what he calls a "fairly large helm installation" configured for high availability: multiple replicas, kube-state-metrics, container log collection. He says it takes two to three minutes for data to appear.

Then the tour: the Kubernetes overview and explorer, every namespace (including the monitoring namespace that kube-prometheus just created, a nice touch), and the drill-down on a single pod showing its cluster, service, host, deployment, replica set, IPs, metadata, related resources, logs and metrics, all in one place. Signing up is free, and he says he has been demoing Datadog for a long time without a bill because he deletes everything straight after.

He does not pretend the SaaS side is cheap. "Now, Datadog is expensive, don't get me wrong," Michael Levan said at Conf42 Observability 2024. He even refuses to call it the more enterprise-grade option, since the Grafana and Prometheus stack can give the same feel. What you buy is a stack someone else runs, with support behind it.

## So which one should you pick?

His closing line is the takeaway of the whole session: "Either way you're paying. You're either paying engineers to manage it and the infrastructure to run it on, or you're paying a SaaS solution." The right answer depends on your organisation, not on the licence.

## Who should watch

Engineers standing up monitoring for a first production Kubernetes cluster, and leads who need a quick, vendor-neutral way to frame the build versus buy conversation. If you already run a tuned Prometheus, Loki and Tempo setup, this is a 101 and you can skip it.

## Related Conf42 talks

- Prathamesh Sonpatki's [handbook for OpenTelemetry metrics](https://www.conf42.com/DevOps_2024_Prathamesh_Sonpatki_handbook_opentelemetry_metrics) at Conf42 DevOps 2024.
- Samuel Arogbonlo on [logs and metrics with Prometheus](https://www.conf42.com/Site_Reliability_Engineering_2022_Samuel_Arogbonlo_logmetrics_prometheus) at Conf42 SRE 2022.
- Michael Levan again, on [Kubernetes cost and resource optimisation](https://www.conf42.com/Kube_Native_2023_Michael_Levan_cost_resource_optimization) at Conf42 Kube Native 2023, the natural sequel once you accept you are paying either way.

[Watch Michael Levan's talk](https://www.conf42.com/Observability_2024_Michael_Levan_kubernetes_monitoring_observability)

[Watch the talk on YouTube](https://youtu.be/QOC6-a80EHs).

## Watch the talk

[Kubernetes Monitoring and Observability](https://www.conf42.com/Observability_2024_Michael_Levan_kubernetes_monitoring_observability) at Conf42 Observability 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

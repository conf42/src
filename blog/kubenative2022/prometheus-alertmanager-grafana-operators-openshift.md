# From a curl loop to a Slack alert - Kubernetes monitoring with operators

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/kubenative2022/prometheus-alertmanager-grafana-operators-openshift

In short: Twinkll Sisodia (Red Hat) at Conf42 Kube Native 2022 on wiring Prometheus, Alertmanager and Grafana into a cluster with operators

Monitoring a Kubernetes app takes three custom resources and a role binding before the first alert fires. At Conf42 Kube Native 2022, Twinkll Sisodia, Software Engineer at Red Hat, builds that pipeline end to end on an OpenShift Dedicated cluster: an observability operator deploys Prometheus and Alertmanager, ServiceMonitors and PrometheusRules tell them what to watch, alerts land in Slack, and the Grafana operator turns the same metrics into a dashboard.

It is a beginner-friendly, demo-led talk. If you have never connected the Prometheus custom resources together, this is a clear 20-minute map of which piece does what.

## Why monitor at all?

Sisodia frames it with security cameras.

Twinkll Sisodia said at Conf42 Kube Native 2022: "we have few tools like Prometheus Grafana which is like cctvs for our system."

The things worth catching are concrete: CPU, memory or storage approaching critical limits, and Kubernetes resources such as pods and deployments failing or not running at the desired count. Prometheus, originally built at SoundCloud, stores metrics as time series with labels, and was designed for dynamic container environments where servers come and go and nobody can see inside every one by hand.

## Which pieces do you need?

Three Prometheus Operator resources carry the setup:

- **ServiceMonitor**: which services Prometheus scrapes, via a namespace selector, a label selector (here the label for an app called blue) and the endpoint port. A PodMonitor does the same for pods.
- **PrometheusRule**: recording rules, which precompute frequently used queries, and alerting rules with thresholds. The demo rule fires a low-load alert once the app sees more than 20 requests per minute, with medium and high tiers above it.
- **Alertmanager config**: receivers and routing. Here a secret holding the Slack API URL and the channel; PagerDuty and others work the same way.

On the Grafana side, the Grafana operator needs a Grafana instance, a data source pointing at the Prometheus service URL with type Prometheus, and dashboards.

## The demo: blue app, monitor namespace

The architecture is simple and realistic. The blue application runs in its own blue namespace; the observability operator and its Prometheus and Alertmanager instances live in a monitor namespace. Sisodia creates the ServiceMonitor, the PrometheusRule and the Alertmanager secret, then the step that is easy to forget: a ClusterRole and ClusterRoleBinding so the monitor namespace may scrape metrics from the blue namespace.

Port-forwarding Prometheus shows the alerting and recording rules and the blue app up under targets. Then the load test, which is a curl loop of about 25 requests. Within 25 to 30 seconds the low-load and medium-load alerts pop into the Slack channel, each with its metadata: alert name, container, endpoint IP and namespace.

For Grafana, the operator is installed from OperatorHub into the same monitor namespace, then an instance and the data source. After a port forward to 3000 and a data source test, an imported dashboard shows recent alerts and their states, requests per minute for the blue app, response status, process CPU, and the up metric: one each for Alertmanager, the blue app and Prometheus.

## Who should watch

Developers and new SREs who have heard of Prometheus and Grafana but have not connected ServiceMonitors, rules and Alertmanager receivers to a real app. It is OpenShift-flavoured (OperatorHub, an OpenShift Dedicated cluster) but the custom resources are the same on any Kubernetes with the Prometheus Operator. Experienced operators of a monitoring stack will find nothing new; the full hands-on steps are in the speaker's GitHub repository.

## Related Conf42 talks

- Aliaksandr Valialkin on [Kubernetes monitoring](https://www.conf42.com/Site_Reliability_Engineering_2022_Aliaksandr_Valialkin_kubernetes_monitoring) at Conf42 SRE 2022.
- Michael McAllister on [the four golden signals for monitoring service health](https://www.conf42.com/Site_Reliability_Engineering_2022_Michael_McAllister_four_golden_signals_monitoring_health_service), for deciding which alerts to write.
- Rob Richardson on [horizontal autoscaling with Kubernetes](https://www.conf42.com/Kube_Native_2022_Rob_Richardson_horizontal_autoscaling), which puts the same Prometheus metrics to work scaling pods, at the same event.

[Watch Twinkll Sisodia's talk](https://www.conf42.com/Kube_Native_2022_Twinkll_Sisodia_kubernetes_cluster_monitoring)

[Watch the talk on YouTube](https://youtu.be/VKl51fi2gm0).

## Watch the talk

[Let's talk about Kubernetes Cluster Monitoring](https://www.conf42.com/Kube_Native_2022_Twinkll_Sisodia_kubernetes_cluster_monitoring) at Conf42 Kube Native 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

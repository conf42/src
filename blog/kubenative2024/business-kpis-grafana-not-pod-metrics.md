# Green pod dashboards, broken checkout, and how Wix monitors the funnel

Conf42 Blog, 2026-12-11. https://www.conf42.com/blog/kubenative2024/business-kpis-grafana-not-pod-metrics

In short: Or Rozenzweig (Wix) at Conf42 Kube Native 2024 on business-driven monitoring with Prometheus, Loki and Grafana, tracking funnel KPIs instead of pods

Every pod can be healthy while buyers cannot pick a delivery option at checkout. At Conf42 Kube Native 2024, Or Rozenzweig, Backend Developer on the Wix e-commerce platform, argues for business-driven monitoring: map the product funnel, put metrics on every step, and alert on business KPIs such as delivery-step conversion instead of only latency and errors. Then he builds the dashboard live in Grafana.

## Why aren't pod metrics enough?

Wix has excellent out-of-the-box monitoring, and Or's point is that it is scoped to a single microservice or even a single pod. The scale makes the problem obvious: Wix powers over 10 million sites, 1 million of them e-commerce, and its microservices expose over 150 million unique metrics per hour and half a trillion logs a day. Latency and error rates for one service tell you nothing about whether a buyer got through checkout.

He is clear this is not developers doing analysts' work. Analysts measure KPIs monthly for growth; this is end-to-end monitoring of product funnels to catch user-facing bugs before users report them.

## Three steps and three open source tools

The toolbox is Loki for logs, Prometheus for metrics and Grafana for visualisation and alerts. All open source; at a low-budget startup Or ran them on premises with Docker Compose, so no big-company platform is required.

The method:

1. **Map the funnels and define KPIs.** Identify the crucial flows, break them into steps, and bring product and business analysts in. Every funnel needs at least one KPI. For Wix e-commerce the big one is checkout conversion, with per-step KPIs inside it.
2. **Light up the dark spots with metrics.** Instrument not just error paths but the paths that mean the product is working. Be generous; with Prometheus and Grafana wired up, a new metric is one line of code and one line in Grafana.
3. **Visualise it in Grafana**, picking the panel type that fits each step.

## Labels are power, and a footgun

The real-world example is Wix's delivery system, which calls carriers such as USPS for live delivery options and costs during checkout. A single success metric gave a blurry picture: something succeeded, something failed, but which carrier? Adding the carrier ID as a label turned one metric into dozens of monitored flows, one per carrier, with a `by (carrier)` at the end of the query.

The catch is cardinality. Every new label value is a new metric series, and an unbounded label can push a service into spending all its effort on being monitored until it stops being monitored, and then stops working. Wix even alerts on how many metrics each service exposes.

"Wix actually exposes a monitoring alert on the number of metrics we use for monitoring, which is a monitoring cannibalism, if you ask me," Or Rozenzweig said at Conf42 Kube Native 2024.

## The demo: four panels for one funnel

Starting from an empty dashboard on top of Prometheus, Or builds the delivery funnel in four steps, using `sum` to aggregate across pods (the business does not care which pod) and Wix's m1_rate, a one-minute average, for smoother graphs:

- Calls to the delivery system's entry point, as the count of buyers who want delivery.
- Active delivery carriers per request, switched from a time series to a stat panel showing the mean.
- Successful carrier API calls, then failed ones, broken down by carrier label. One app shows up failing frequently, which is exactly the kind of thing he can go and fix.
- Delivery step conversion, using the analysts' metrics: delivery method completion divided by the contact details step before it.

He then adds an alert routed to the on-call channel, because in a week or two everyone forgets the dashboard exists, and recommends a linked investigation dashboard with filters, ready-made queries and latest logs to go from business symptom to root cause fast.

## Who should watch

Backend developers who own features end to end, SREs whose dashboards are all green during incidents, and anyone about to add a label with user IDs in it. His closing line is that monitoring is how you become the owner of a product rather than only its developer.

## Related Conf42 talks

- Erwin de Keijzer on [GitOps dashboards with Perses](https://www.conf42.com/Kube_Native_2024_Erwin_de_Keijzer_gitops_perses_dashboard_visualization), also at Conf42 Kube Native 2024.
- Siri Varma Vegiraju on [simplifying multicloud observability](https://www.conf42.com/Kube_Native_2024_Siri_Varma_Vegiraju_multicloud_observability_simplification), same event.
- Joe Blubaugh on [SLOs](https://www.conf42.com/DevOps_2023_Joe_Blubaugh_bed_less_slo) at Conf42 DevOps 2023.

[Watch Or Rozenzweig's talk](https://www.conf42.com/Kube_Native_2024_Or_Rozenzweig_business_monitoring_pods_monitoring)

[Watch the talk on YouTube](https://youtu.be/j5gZlJqZcto).

## Watch the talk

[How to monitor your business, and not just your pods](https://www.conf42.com/Kube_Native_2024_Or_Rozenzweig_business_monitoring_pods_monitoring) at Conf42 Kube Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

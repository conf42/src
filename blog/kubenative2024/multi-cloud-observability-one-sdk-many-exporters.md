# Multi-cloud observability is an SDK problem before it's a dashboard one

Conf42 Blog, 2026-12-11. https://www.conf42.com/blog/kubenative2024/multi-cloud-observability-one-sdk-many-exporters

In short: Siri Varma Vegiraju (Microsoft) at Conf42 Kube Native 2024 on replacing per-cloud monitoring SDKs with OpenTelemetry plus one exporter per provider.

Run on three clouds and you end up with three monitoring SDKs, three dashboards and an on-call engineer who has to debug the dashboards before they can debug the outage. At Conf42 Kube Native 2024, Siri Varma Vegiraju, Software Development Engineer at Microsoft, argued that the fix starts in the code: emit everything through the OpenTelemetry SDK once, let a per-provider exporter do the translation, and put Grafana on top for a single view.

It is an introductory talk, clear and well paced, aimed at teams that have drifted into multi-cloud and are now paying for it in instrumentation sprawl.

## Why do teams end up on several clouds?

Siri opened with the survey figure that 98% of enterprises use or plan to use multiple clouds, then gave three reasons. Data sovereignty: serve customers in many countries and each set of privacy and data protection laws can push you to a provider that fits. Vendor lock-in: a provider can raise a price, change a service or deprecate it, and the business should survive that. Cost: providers differ on egress, compute, network and storage pricing, and a team that can mix them pays less.

None of that is controversial. The interesting part is what it does to observability.

## What breaks when every cloud brings its own SDK?

With one cloud, the code is simple: one monitoring SDK emits metrics to one provider dashboard. With two or three, you import two or three SDKs, each with its own versioning, deprecations and semantics, and you maintain all of them. The dashboards differ too, down to how they aggregate: some sample at five minutes, some at one, and someone has to document which is which.

Siri's sharpest point was about who pays for that: "The on calls In addition to be debugging the service outages are also debugging the dashboards now." Add the cost of hiring and training engineers who know every provider's tooling, and the observability bill grows faster than the infrastructure.

## How does OpenTelemetry flatten it?

The goal he set was a single pane of glass, which in turn requires being provider-agnostic. OpenTelemetry, a CNCF project supported by AWS, Azure, GCP and Oracle, provides that through five pieces:

- **Specification**: matters when someone implements OpenTelemetry for a language; most teams never touch it.
- **Semantics**: the shared schema that makes a unified view possible.
- **SDK**: what your service calls to emit metrics, logs and traces, available in C#, Java, Go, Ruby and more.
- **Exporter**: translates OpenTelemetry data into what a given backend understands. Azure Monitor, AWS and Google Cloud each have one.
- **Backend**: the provider itself, or Prometheus and Jaeger.

The before-and-after architecture is the practical heart of the talk. Before: a VM, a service and the Azure Monitor SDK, welded to Azure. After: the same service calls the OpenTelemetry SDK, and the Azure exporter ships the data. He stressed that the exporter is not a sidecar, just another package or Maven dependency imported into the service. Adding a second cloud means adding a second exporter to the list of extensions; the namespace and the code that emits metrics do not change.

## One dashboard, then the rest of the toolbox

For the single view, Siri pointed at Grafana pulling in data from all the providers, so developers debug in one place. He closed with the wider open source set that plugs into the same SDK: Prometheus for metrics, Loki for logs in Grafana alongside metrics, and Zipkin and Jaeger for traces. His summary: "As multi cloud architecture keeps growing it is very important that organizations make vendor agnostic strategy part of their architecture and part of their culture."

## Who should watch

Engineers and leads whose services emit telemetry through a cloud vendor's SDK and who suspect a second provider is coming. If you already run the OpenTelemetry Collector in production, this is a refresher; there is no collector topology or sampling discussion.

## Related Conf42 talks

- Bruno Ferreira on [the OpenTelemetry Collector](https://www.conf42.com/DevOps_2024_Bruno_Ferreira_observability_opentelemetry_collector) at Conf42 DevOps 2024 - the next step once the SDK is in place.
- Nocnica Mellifera on [open source observability with OpenTelemetry](https://www.conf42.com/DevOps_2023_Nocnica_Mellifera_open_source_observability_opentelemetry) at Conf42 DevOps 2023.
- Arun Pandiyan Perumal on [managing multi-cloud](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Arun_Pandiyan_Perumal_managing_multi_cloud) at Conf42 SRE 2025.

[Watch Siri Varma Vegiraju's talk](https://www.conf42.com/Kube_Native_2024_Siri_Varma_Vegiraju_multicloud_observability_simplification)

[Watch the talk on YouTube](https://youtu.be/9tXkVHqOnqg).

## Watch the talk

[Simplifying Multi-Cloud Observability](https://www.conf42.com/Kube_Native_2024_Siri_Varma_Vegiraju_multicloud_observability_simplification) at Conf42 Kube Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

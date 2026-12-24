# Your Istio mesh is already emitting the metrics you need

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/platform2024/istio-metrics-from-envoy-sidecars

In short: Siddhartha Khare (New Relic) at Conf42 Platform Engineering 2024 on the Envoy metrics every Istio mesh exposes and how to chart them

The nice thing about a service mesh is that every request already passes through a proxy that counts it. At Conf42 Platform Engineering 2024, Siddhartha Khare, Senior Technical Account Manager at New Relic, gives a compact introduction to Istio and its observability: what the control and data planes do, which metrics the Envoy sidecars expose for free, and a short demo charting them for a Kubernetes cluster in New Relic.

Set expectations: this is a short, introductory talk. If you've never looked at what an Istio mesh reports, it is a quick orientation; mesh veterans will know most of it.

## Why do microservices need a mesh at all?

He starts from the microservices definition: independently deployable, loosely coupled services organised around business capabilities, each usually owned by one small team. The autonomy is the point, and also the problem, because the traffic between all those services needs managing somewhere.

Istio is that somewhere: a dedicated infrastructure layer added transparently to your applications. It handles load balancing for HTTP traffic, routing rules, failovers, and fault injection rules you can use to run chaos experiments against your own services.

## Control plane and data plane, briefly

The control plane he describes is the classic component split:

- **Pilot** configures the proxies at runtime and propagates new configuration to them.
- **Citadel** issues certificates and rotates them, effectively the mesh's internal certificate authority.
- **Galley** validates configuration and hands it to Pilot for distribution.

(Recent Istio releases ship these together as a single `istiod`, but the responsibilities are the same.)

The data plane is Envoy, injected as a sidecar next to each application container in the pod. Make sure sidecar injection is enabled, because Envoy carries all traffic between services and out to external ones. Without it, as he puts it, nothing will work.

## Which metrics should you watch?

This is the useful part. "Istio's envoy proxies automatically collect and report the detailed metrics" through a Prometheus endpoint, Siddhartha Khare said at Conf42 Platform Engineering 2024, so the data is there before you install anything. The ones he highlights:

- `istio_requests_total`, a counter of requests handled by the proxy, which you can break down by destination service.
- `istio_request_duration_milliseconds`, a distribution of how long the proxy takes to process HTTP requests.
- `istio_request_bytes` and `istio_response_bytes`, the sizes of HTTP request and response bodies.
- `istio_tcp_connections_opened_total` for TCP traffic.

Beyond those there is a long tail: certificate expiry metrics for the agent, Go runtime metrics for routines and threads, and the full set of Envoy metrics.

## What does it look like in a real cluster?

The demo connects a cluster named after the conference through New Relic's Kubernetes integration, then drills from the cluster overview to the Istio ingress pod: CPU utilisation, throttling, memory, and the ingress logs over a wider time window.

From there he builds the views most teams want, using NRQL, New Relic's query language: request volume per minute by pod and app, request duration, traffic into the front end and the back end with its source (in his setup a sleep pod and the front end generating database traffic), outbound requests split by response code so the 200s and 404s are visible, a histogram of client request latency, and a percentage breakdown of response codes.

It's a New Relic demo, and he says plainly that any tool scraping the Prometheus endpoint will do the same job.

## Who should watch

Engineers who just inherited an Istio mesh and want to know what it can already tell them, or teams choosing between mesh dashboards. If you want sidecar-less meshes or deep Envoy tuning, try the related talks.

## Related Conf42 talks

- Rosemary Wang's [introduction to service mesh](https://www.conf42.com/Cloud_Native_2022_Rosemary_Wang_introduction_service_mesh).
- Gufran Mirza on [securing Kubernetes with the Istio service mesh](https://www.conf42.com/DevSecOps_2023_Gufran_Mirza_securing_kubernetes_istio_service_mesh).
- Rohit Ghumare on [sidecar-less service mesh](https://www.conf42.com/Platform_Engineering_2023_Rohit_Ghumare_sidecarless_service_mesh__is_it_a_dream_or_a_reality_).

[Watch Siddhartha Khare's talk](https://www.conf42.com/Platform_Engineering_2024_Siddhartha_Khare_istio_observability_road)

[Watch the talk on YouTube](https://youtu.be/GZff7pUS35k).

## Watch the talk

[The Road Ahead: Istio Observability](https://www.conf42.com/Platform_Engineering_2024_Siddhartha_Khare_istio_observability_road) at Conf42 Platform Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

# An API gateway is a traffic cop at the edge of town, not a service mesh

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/kubenative2023/service-mesh-traffic-cop-istio-linkerd

In short: Rob Richardson (The Church of Jesus Christ of Latter-day Saints) at Conf42 Kube Native 2023 on when a service mesh earns its cost, with Linkerd and Istio demos

Inside a Kubernetes cluster, by default, your services talk to each other over unencrypted HTTP, and nothing stops a rogue pod from calling them. At Conf42 Kube Native 2023, Rob Richardson, Portfolio Architect at The Church of Jesus Christ of Latter-day Saints, explains what a service mesh does about that, demos Linkerd and Istio side by side, and ends with the part most mesh talks skip: when the extra containers are not worth it.

It is an introductory talk, and a well-built one. If you have been told you need a mesh and want to know whether that is true, start here.

## Why isn't the API gateway enough?

His framing is a growing town. Traffic gets congested, so someone puts a traffic cop at the edge of town who penalises anyone too fast or too slow. Traffic flows, but "we optimized mediocrity." What you want is cars that coordinate with each other.

The API gateway is that cop. It is a great fence for north-south traffic: monitoring inbound calls, counting usage for billing. But it sees nothing of east-west traffic, the calls microservices make to each other and to each other's data stores. A service mesh covers both.

## How does a mesh work?

He walks a single call. Service A talks to a proxy in its own pod over localhost. The proxy asks the mesh control plane (separate from the cluster's) whether A may call B. B's proxy asks whether it may accept traffic from A. If both say yes, the proxies open a mutual TLS tunnel, with certificates bound to the mesh's trust chain and possibly your PKI. Neither service changes a line of code.

Everything else follows from routing all traffic through Envoy proxies. The talk groups the payoff into crawl, walk and run:

- **Crawl**: monitoring, logging of status codes and call chains, service health (500s and high latency).
- **Walk**: intelligent routing for A/B tests, beta channels and canaries, plus circuit breakers. Without one, every client retries a struggling service the moment it comes back, and it falls over again.
- **Run**: a live network topology built from real traffic, which you can compare with the architect's diagram to spot the feature flag someone forgot to turn back on, and distributed traces.

## Linkerd or Istio?

He compares philosophies rather than feature lists, since both move fast. Linkerd puts everything you need to start in the box, installs smoothly and contributed much of the Rust networking stack it runs on; go beyond its features and you reach for third parties. Istio assembles the best open-source projects and lets you switch features on and off by profile.

The Linkerd demo is the install path: CLI, `linkerd check --pre`, CRDs, install, `linkerd check` (which waits until everything is ready), the viz extension, then the dashboard with namespaces, deployments, success rates and who-calls-what, also available from `linkerd stat` and through Prometheus.

The Istio demo uses the Bookinfo sample with three versions of the reviews service: no stars, black stars, red stars. With VirtualService rules he sends 100% to v1, then 80/20 to v2, then all to v2, then a canary where user jason gets v3 while everyone else stays on v2, then all to v3. No downtime at any step. Then the dashboards: Prometheus for `istio_requests_total`, Grafana's control-plane dashboard, a Jaeger trace showing that the details service is not where time goes, and Kiali's graph with an unused v1 fading to grey.

## When is a mesh worth it?

It costs something. You run roughly twice the containers; Envoy is leaner than a Java Tomcat app, so maybe one and a third to one and a half times the workload, and you pay to host it. His case for paying:

- A mix of trusted and untrusted workloads: PKI or PCI services that need a virtual cage, multi-tenant clusters, code run on behalf of others.
- Hard boundaries between tenants, because "namespaces are an organizational boundary, not a security boundary," he said at Conf42 Kube Native 2023.
- Encryption in depth inside the cluster, not just at the front door. If mTLS is all you need, he suggests a lighter-weight option; with observability and control on top, a mesh fits.
- Routing features like A/B tests and beta channels, alongside the other needs.

If you have one microservice, he notes, a mesh might be overkill.

## Who should watch

Engineers deciding whether to adopt a mesh, and anyone who has to justify one to whoever pays the cloud bill. If you already know Istio well, the cost-and-fit section is the part to keep.

## Related Conf42 talks

- Md Azmal on [Istio ambient mesh without sidecars](https://www.conf42.com/Kube_Native_2023_Md_Azmal_ambient_mesh_sidecar_zero_trust), also at Conf42 Kube Native 2023.
- Rosemary Wang's [introduction to service mesh](https://www.conf42.com/Cloud_Native_2022_Rosemary_Wang_introduction_service_mesh) at Conf42 Cloud Native 2022.
- Gufran Mirza on [securing Kubernetes with Istio](https://www.conf42.com/DevSecOps_2023_Gufran_Mirza_securing_kubernetes_istio_service_mesh).

[Watch Rob Richardson's talk](https://www.conf42.com/Kube_Native_2023_Rob_Richardson_service_mess_service_mesh)

[Watch the talk on YouTube](https://youtu.be/Op4682Q4ibI).

## Watch the talk

[Service Mess to Service Mesh](https://www.conf42.com/Kube_Native_2023_Rob_Richardson_service_mess_service_mesh) at Conf42 Kube Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

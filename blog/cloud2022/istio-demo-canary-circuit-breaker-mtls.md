# A 20-second bug fixed with routing rules, not a redeploy

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/cloud2022/istio-demo-canary-circuit-breaker-mtls

In short: Jason Dudash (Red Hat) at Conf42 Cloud Native 2022 on Istio service mesh, from the fallacies of distributed computing to canaries, circuit breakers and mTLS

A user profile service that takes 20 seconds to answer is a bad day. Fixing it by shifting traffic back to the old version, with no code change and no redeploy, is the point of Jason Dudash's talk at Conf42 Cloud Native 2022. The Chief Architect at Red Hat explains why service meshes exist and then demos an Istio-based mesh on OpenShift: finding the slow version, rolling it back, canarying the fix, tripping a circuit breaker and turning on mutual TLS.

He warns up front that it is a fire hose. It is, in a good way.

## Why do microservices need a mesh at all?

His starting point is the fallacies of distributed computing, identified more than 25 years ago: the network is not reliable, latency is not zero, bandwidth is finite, security gets overlooked. Microservices make those problems bigger, because one application becomes many small services with chains of network calls between them. Everything looks fine in dev and QA, then production load arrives. "And scaling up isn't like the solution that fixes a lot of the problems you have," Jason Dudash said at Conf42 Cloud Native 2022.

The historical fix was libraries baked into every service, Netflix's Eureka and Zuul being the famous ones. That works until you also write services in Go and Node.js and have to replicate the same plumbing in every language. The mesh moves it into the platform.

His analogy: a small town gets by without traffic lights, a city does not. Police, speed limits, bike lanes and stoplights are the control plane; traffic cameras are the observability.

## Data plane and control plane

Under the hood, each application pod gets an Envoy sidecar, a fast proxy that accepts new configuration through an API without reloading. That is the data plane. Policy lives in the control plane, which pushes it to all proxies, so you never configure hundreds of proxies by hand. Once services are in the mesh, policy changes need no new code, no rebuild and no redeploy.

## What does the demo show?

The app is a small boards application with single sign-on, a UI, a board service backed by MongoDB, and a user profile service running in two versions. Load comes from a couple of shell loops.

- **Find the problem**: Kiali draws the service graph with traffic and success rates. Grafana shows user profile v2 taking 20 seconds against three to five milliseconds for v1. The distributed tracing view confirms it at the end of the call chain.
- **Roll back by routing**: a destination rule and virtual service flip all traffic to v1, and the profile page loads again. Kiali even flags a deliberately broken destination rule.
- **Canary the fix**: v3 is deployed and gets 10% of traffic while v1 keeps 90%, then 50/50, then all of it.
- **Circuit breaking**: an outlier section in the destination rule ejects failing instances. He deletes the v3 pod mid-load; v3 starts throwing errors and the traffic lands back on v1.
- **mTLS**: before, any container in the cluster can curl the services. A PeerAuthentication policy plus destination rules for mutual TLS, and the same curl fails because it is not a known mesh identity. The OpenShift console can do the same with checkboxes. He also points at request authentication for validating JSON web tokens and authorization policies for access control.

## Who should watch

Developers and architects who have heard the term service mesh and want to see what it does in 30 minutes, and teams on OpenShift weighing whether to turn Service Mesh on. It is an introduction with a solid demo, not an operations guide for running Istio at scale.

## Related Conf42 talks

- Rosemary Wang's [developer's introduction to service mesh](https://www.conf42.com/Cloud_Native_2022_Rosemary_Wang_introduction_service_mesh), the Consul and Envoy view from the same event.
- Siddhartha Khare on [Istio observability](https://www.conf42.com/Platform_Engineering_2024_Siddhartha_Khare_istio_observability_road) at Conf42 Platform Engineering 2024.
- Gufran Mirza on [securing Kubernetes with the Istio service mesh](https://www.conf42.com/DevSecOps_2023_Gufran_Mirza_securing_kubernetes_istio_service_mesh) at Conf42 DevSecOps 2023.

[Watch Jason Dudash's talk](https://www.conf42.com/Cloud_Native_2022_Jason_Dudash_service_mesh_in_action)

[Watch the talk on YouTube](https://youtu.be/Hn9snYYzeBI).

## Watch the talk

[An Introduction to Service Mesh in Action](https://www.conf42.com/Cloud_Native_2022_Jason_Dudash_service_mesh_in_action) at Conf42 Cloud Native 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

# Istio ambient mesh, or how to stop doubling your container count

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/kubenative2023/istio-ambient-mesh-drops-the-sidecar

In short: Abdel Sghiouar (Google) at Conf42 Kube Native 2023 on Istio ambient mesh, which swaps per-pod sidecars for per-node ztunnels and waypoint proxies

Abdel Sghiouar, Senior Cloud Developer Advocate at Google, co-host of the Kubernetes Podcast from Google and a CNCF Ambassador, used his Conf42 Kube Native 2023 talk to explain Istio ambient mesh: the mode that removes the sidecar from every pod and moves the mesh into a per-node proxy called ztunnel, with an optional per-namespace waypoint proxy for layer 7 work. The pitch is the same control plane, a much cheaper data plane, and no pod restarts to join the mesh.

It is an introduction, with no demo, and it moves fast. He says so himself and suggests slowing the video down.

## What does a sidecar actually cost?

He starts with classic Istio. The control plane, istiod, is a stateless deployment in the istio-system namespace. The data plane is Envoy, the proxy open-sourced by Lyft, injected as a second container into every pod in a labelled namespace. Each sidecar downloads its config, policies, the full routing table and certificates for mTLS, then talks directly to the other sidecars' pod IPs instead of the Service's cluster IP. That every-pod-to-every-pod pattern is where the word mesh in service mesh comes from.

Sidecars carry three problems, in his telling:

- **They are invasive.** Labelling a namespace does nothing until you restart the workloads, so teams tend to bundle an Istio rollout into a cluster upgrade, which is two big changes at once and a change manager's nightmare.
- **Protocol gaps.** He first says TCP, then corrects himself to UDP, as the traffic sidecar Istio can't handle.
- **Resources.** Citing the Istio 1.18 benchmark, he puts a sidecar at roughly 0.3 to 0.4 vCPU and 40 to 50 MB of memory for a service handling 1,000 requests per second, per pod.

"Essentially the moment you add istio, you're doubling up the number of containers in your cluster and that's an issue," Abdel Sghiouar said at Conf42 Kube Native 2023.

## How does ambient mesh split the work?

The design goals: non-disruptive to workloads, interoperable with sidecar-based Istio (because real adoption is a migration), and simple to switch on and off. The data path is split into two layers.

- **ztunnel**, a new proxy written in Rust, runs as a DaemonSet, one per node. It is stateless, handles authentication and encryption, and covers layer 4 policy and telemetry. It also keeps the workload identity, so the receiving pod still sees the caller's service account rather than the node's.
- **Waypoint proxy**, still Envoy, runs per namespace and only when you need layer 7: authorization policies that read HTTP headers, advanced traffic management. Also stateless, also scalable.

So if all you wanted from Istio was mTLS, you run the secure overlay and never deploy a waypoint. Joining the mesh no longer means restarts: Istio's CNI redirects pod traffic to the local ztunnel.

## What is HBONE?

The tunnel protocol between ztunnels and waypoints. With sidecars, every client connection to a different port opens a new TCP connection between proxies. HBONE multiplexes the traffic over a single mTLS connection using HTTP CONNECT, which he argues performs better than sidecar-to-sidecar connections.

## Why does Gateway API show up in a mesh talk?

Because Istio is moving its traffic management onto it. He walks through the old way, a VirtualService and DestinationRule sending 95% of traffic to service B v1 and 5% to v2, then introduces the Kubernetes Gateway API as the successor to Ingress: GatewayClass from the infrastructure provider, Gateway for the load balancer, HTTPRoute (plus TCP and TLS routes) owned by each app team, and cross-namespace routing that Ingress could not do. Header-based canaries and weighted splits are native fields instead of vendor annotations that never agree with each other.

The reasons for adopting it are refreshingly short. Reason one, he says, is that no one needs more CRDs. Reason two: Gateway API is an upstream API that every cluster will eventually ship with. He notes Istio and Linkerd both support it for routing already.

## Who should watch?

Platform engineers who skipped Istio because of the sidecar tax, and existing Istio users wondering what ambient changes. If you already run ambient in production, this is a refresher; if you have never touched a mesh, the first ten minutes double as a decent primer.

## Related Conf42 talks

- Md Azmal on [ambient mesh, sidecars and zero trust](https://www.conf42.com/Kube_Native_2023_Md_Azmal_ambient_mesh_sidecar_zero_trust) at the same event.
- Shane Utt on [moving beyond Kubernetes Ingress to Gateway API](https://www.conf42.com/Cloud_Native_2023_Shane_Utt_beyondkubernetes_ingress_gateway_api) at Conf42 Cloud Native 2023.
- Rosemary Wang's [introduction to service mesh](https://www.conf42.com/Cloud_Native_2022_Rosemary_Wang_introduction_service_mesh) at Conf42 Cloud Native 2022.

[Watch Abdel Sghiouar's talk](https://www.conf42.com/Kube_Native_2023_Abdel_Sghiouar_ambient_mesh)

[Watch the talk on YouTube](https://youtu.be/WOKrH52xXBs).

## Watch the talk

[Introduction to Ambient Mesh](https://www.conf42.com/Kube_Native_2023_Abdel_Sghiouar_ambient_mesh) at Conf42 Kube Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

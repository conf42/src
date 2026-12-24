# Istio ambient mesh, demoed: label a namespace, get mTLS, skip the sidecars

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/kubenative2023/istio-ambient-mesh-ztunnel-waypoint-demo

In short: Md Azmal (IMESH) at Conf42 Kube Native 2023 on Istio ambient mesh, ztunnel and waypoint proxies for zero-trust mTLS and L7 policy without sidecars

The best moment in this talk is a tcpdump. At Conf42 Kube Native 2023, Md Azmal, founding engineer at IMESH, curls an echo server across two nodes and the request body sits in plain text on the wire. He installs Istio with the ambient profile, labels the namespaces, curls again, and the same capture shows only encrypted traffic. No pod restarted, no sidecar injected. That is the pitch for Istio ambient mesh, and the rest of the talk is a full demo of what you still get without sidecars: L4 and L7 authorization, canary routing and the usual observability stack.

## What is wrong with sidecars?

He gives the classic Istio picture first: a control plane injects an Envoy sidecar into every pod of a labelled namespace, and that sidecar handles traffic management, observability and mTLS. The costs he lists:

- Injection modifies the pod spec and redirects traffic inside the pod.
- At 4,000 or 5,000 pods, even a lightweight sidecar adds up to massive resource use.
- Traffic capture and HTTP processing, which are computationally expensive, all happen in every sidecar, at both L4 and L7.
- Upgrading means restarting the application. "If you have to update the sidecar, then good luck," he said at Conf42 Kube Native 2023.
- Server-first protocols interfere with permissive mTLS, and non-conformant HTTP implementations can break.

## How does ambient mesh split the work?

By layer. A per-node ztunnel (zero trust tunnel), written in Rust, does only L4: mTLS, simple authorization, TCP metrics and routing. It never parses HTTP, which keeps it light. Waypoint proxies, which are plain Envoy pods deployed per namespace or per service account, handle L7: rich authorization, HTTP metrics, routing, retries and the rest. Waypoints are optional and scale like any other Deployment.

Between them, ztunnels speak HBONE (HTTP-Based Overlay Network Environment), an HTTP CONNECT tunnel that carries all traffic through a single port, 15008. One port means fewer connections to manage, cleaner interoperability with load balancers and better handling of server-first protocols such as MySQL.

On security, the ztunnel acts like a SPIFFE node agent: it assumes the identity of workloads on its node, sends a CSR per service account to istiod, and istiod, acting as the CA, signs an X.509 certificate. The SPIFFE ID in each request names the namespace and service account it came from, which is what policies match on.

## What does the demo cover?

The setup is an AKS cluster with two Standard B2ms nodes (2 vCPUs, 8 GiB) on Azure CNI and Istio 1.18.3. Two namespaces hold sleep, not-sleep and echo-server pods; the second has echo server v1 and v2. The code is on his GitHub (MD-AZMAL/ambient-mesh-deep-dive).

1. **Install and enrol.** `istioctl install --set profile=ambient` with an ingress gateway, the Gateway API CRDs, then Prometheus, Grafana and Kiali. Labelling a namespace with `istio.io/dataplane-mode=ambient` puts it in the mesh; ztunnel logs show inbound and outbound connections with identities.
2. **L4 policy.** An empty AuthorizationPolicy denies everything, so curl fails with exit code 56. A second policy allows only the sleep service account in ns1 to reach echo in ns2; not-sleep and even same-namespace callers stay blocked.
3. **Ingress.** A standard Istio Gateway and VirtualService, plus a policy allowing the ingress gateway's service account. The browser gets a response with Envoy headers.
4. **L7 policy.** `istioctl x waypoint generate` for the echo service account emits a Kubernetes Gateway with class istio-waypoint. Once the waypoint exists, calls get an RBAC access denied until an L7 policy allows GET. GET succeeds, POST is denied.
5. **Canary.** A VirtualService with a 90/10 split and a DestinationRule for subsets v1 and v2, the same YAML a sidecar mesh uses. Out of 100 requests, 91 reached v1; the v2 count came back at 16, which he waves off as approximation.
6. **Observability and debugging.** Prometheus shows L4 TCP metrics from ztunnel and L7 metrics from the Envoy-based gateway and waypoint. Kiali draws the graph, Grafana has the control-plane and mesh dashboards, and `istioctl proxy-status` and `istioctl proxy-config all` show what each Envoy knows. Ztunnel is not Envoy, so it is skipped there.

## Who should watch

Teams running sidecar Istio who wince at every upgrade, and anyone choosing a mesh who wants to see ambient mode do real policy work rather than a hello world. Note the date: this is Istio 1.18 with experimental waypoint commands, so check current docs before copying flags.

## Related Conf42 talks

- Abdel Sghiouar on [ambient mesh](https://www.conf42.com/Kube_Native_2023_Abdel_Sghiouar_ambient_mesh), also at Conf42 Kube Native 2023.
- Rob Richardson on [going from service mess to service mesh](https://www.conf42.com/Kube_Native_2023_Rob_Richardson_service_mess_service_mesh) at the same event.
- Rohit Ghumare asks whether a [sidecarless service mesh is a dream or a reality](https://www.conf42.com/Platform_Engineering_2023_Rohit_Ghumare_sidecarless_service_mesh__is_it_a_dream_or_a_reality_).

[Watch Md Azmal's talk](https://www.conf42.com/Kube_Native_2023_Md_Azmal_ambient_mesh_sidecar_zero_trust)

[Watch the talk on YouTube](https://youtu.be/yarjb_O7fBw).

## Watch the talk

[Ambient Mesh: The new sidecar less & faster Istio for zero trust](https://www.conf42.com/Kube_Native_2023_Md_Azmal_ambient_mesh_sidecar_zero_trust) at Conf42 Kube Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

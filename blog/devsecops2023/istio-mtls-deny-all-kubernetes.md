# Istio security in three demos - identity, strict mTLS, deny by default

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/devsecops2023/istio-mtls-deny-all-kubernetes

In short: Gufran Mirza (TrustCore Systems) at Conf42 DevSecOps 2023 on securing Kubernetes traffic with Istio identities, strict mTLS, gateways and deny-all policies

Inside a default Kubernetes cluster, any service can call any other. Gufran Mirza, Co-Founder of TrustCore Systems, used his Conf42 DevSecOps 2023 talk to show how Istio closes that gap in three steps: give every workload a cryptographic identity, require mutual TLS between them, then deny everything and open access one rule at a time. Each step comes with a live demo where you watch requests get dropped.

## What does the sidecar actually do?

Mirza starts with the service mesh basics. Without a mesh, routing, retries, circuit breakers and network policy live inside your application code. With Istio, that infrastructure logic moves into a sidecar proxy (Envoy, written in C++, named istio-proxy in the pod) that sits next to your container and intercepts all incoming and outgoing traffic. The proxy doesn't modify requests; it enforces policy, and when a request fails a policy, your application never sees it.

The practical win is independence. You can change network policy without rolling out the application, and vice versa. Sidecars can be injected by hand, automatically by labelling a namespace, or per deployment through annotations. He also notes that since Istio 1.5 the old separate components (Citadel for certificates, Mixer for telemetry, Galley for config validation) are consolidated into the single control plane.

## Identity comes before policy

You can't write a rule that lets service A call service B until A and B have identities. In most clusters that identity is the Kubernetes service account; GCP service accounts, AWS IAM roles or on-prem user accounts also work.

The flow is neat. When a pod starts, the istio-proxy creates a key pair and sends a certificate signing request to the control plane, which signs a certificate scoped to the service account and returns it over the SDS API. Certificates live in memory, so deleting the container deletes the certificate, and the control plane rotates them before they expire.

## Permissive, strict, disabled

Istio has two kinds of authentication: end-user authentication with JWTs, and service-to-service authentication with mTLS, which is the focus here. Mutual TLS has three modes: permissive (accept plain text and mTLS), strict (mTLS only) and disabled. You can set them mesh-wide, per namespace or per workload. "In general, we want mtls enabled within all of our service mesh applications," Gufran Mirza said at Conf42 DevSecOps 2023.

The first demo makes it concrete. An httpbin service runs in namespace foo inside the mesh with strict mTLS; a sleep pod runs in namespace bar with no sidecar. The sleep pod's request gets a connection reset from httpbin's sidecar. Delete the policy and the same call goes straight through.

## The front door: ingress gateway modes

Exposing services to the outside world goes through the ingress gateway, a reverse proxy at the edge of the mesh that handles TLS. Mirza explains its three TLS modes:

- **PASSTHROUGH**: the gateway doesn't terminate TLS; the client and the application pod do mTLS directly.
- **SIMPLE**: server-side TLS terminated at the gateway, no client certificate needed.
- **MUTUAL**: two-way TLS between client and gateway, terminated at the gateway.

His second demo uses passthrough to an NGINX pod, accepting traffic only on port 443 for one hostname. A request with the client certificate works; port 80 fails with an SSL error, and a different hostname is dropped at the gateway. His advice on the gateway config is to be strict about what you accept, down to minimum TLS versions and cipher suites.

## Authorization: allow nothing, then open up

The third step answers whether service A can send this request to service B. Istio authorization policies support ALLOW, DENY and CUSTOM actions, enforced at runtime by each Envoy proxy. Mirza's recommended starting point is the allow-nothing policy, then incremental ALLOW rules: the database is reachable from the back end, never the front end.

The demo has three services in namespace auth: inventory, users and a third service. One policy lets only the inventory service account make GET requests to the third service; the users service has a policy with no rules, so everything to it is denied. GET from inventory succeeds, POST is forbidden, users is unreachable. Delete the policies and everything opens up again, which is exactly the point.

## Who should watch?

Kubernetes operators who installed Istio for traffic management and never turned on the security half, and anyone who needs a clear explanation of what mTLS modes and gateway TLS modes actually do. The YAML is on screen; this is a hands-on talk.

## Related Conf42 talks

- Fouad Mulla on [protecting container infrastructure and workloads](https://www.conf42.com/DevSecOps_2023_Fouad_Mulla_cloud_security_containers_infra_workloads), also at Conf42 DevSecOps 2023.
- Jason Dudash on [service mesh in action](https://www.conf42.com/Cloud_Native_2022_Jason_Dudash_service_mesh_in_action) at Conf42 Cloud Native 2022.
- Siddhartha Khare on [Istio and the road to observability](https://www.conf42.com/Platform_Engineering_2024_Siddhartha_Khare_istio_observability_road) at Conf42 Platform Engineering 2024.

[Watch Gufran Mirza's talk](https://www.conf42.com/DevSecOps_2023_Gufran_Mirza_securing_kubernetes_istio_service_mesh)

[Watch the talk on YouTube](https://youtu.be/aNqc9tzo4Bc).

## Watch the talk

[Securing Kubernetes Workloads with Istio Service Mesh](https://www.conf42.com/DevSecOps_2023_Gufran_Mirza_securing_kubernetes_istio_service_mesh) at Conf42 DevSecOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

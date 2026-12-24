# mTLS gRPC behind NGINX Ingress on KinD hinges on one controller flag

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/golang2021/mtls-grpc-kind-nginx-ssl-passthrough

In short: Mahendra Bagul (InfraCloud Technologies) at Conf42 Golang 2021 on running an mTLS Go gRPC server behind the NGINX Ingress Controller on a local KinD cluster

Getting mutual TLS working between a gRPC client and a server inside Kubernetes is mostly a question of who terminates TLS, and the answer you want is nobody in the middle. At Conf42 Golang 2021, Mahendra Bagul, an engineer at InfraCloud Technologies, [built the whole setup on a laptop](https://www.conf42.com/Golang_2021_Mahendra_Bagul_KinD_nGinx_Ingress_Controller_Secured_gRPC_server): a three-node KinD cluster, the NGINX Ingress Controller in SSL passthrough mode, a Go gRPC server holding its own certificates, and a Node.js client presenting client certificates from outside the cluster.

The talk is a demo with a short theory primer up front. If you already know Kubernetes basics, the value is in the specific annotations, flags and port mappings, which are exactly the things that cost an afternoon when you get one wrong.

## What is the target architecture?

The primer covers the Kubernetes control plane and worker nodes, NodePort services (the crude way to expose an app, not one he recommends for production) and Ingress as a URL map deciding which service a request reaches, with an ingress controller such as NGINX doing the work. KinD, Kubernetes in Docker, runs every node as a Docker container; originally built for testing Kubernetes itself, it is now common for local development and CI.

The final deployment: a namespace for the demo holding the Go gRPC server deployment, a service in front of it, an Ingress pointing at that service, two ConfigMaps (server address and port, plus a small JSON employee database) and a Secret with the server certificates mounted into the pod. The client runs locally and calls the server through the Ingress host over port 443.

His mTLS explanation is the one to show a junior: client and server each hold a certificate signed by a common certificate authority. The server presents its certificate and the client validates it against the CA; then the client presents its own and the server validates that. Only when both checks pass does the client reach the protected resource.

## Which settings make passthrough work?

Since the client certificate has to reach the Go process, the Ingress must not offload TLS. The pieces that make that happen:

- **KinD config**: one control-plane node and two workers, an `ingress-ready` node label so the NGINX controller lands where it can be reached, and extra port mappings so 443 on the laptop reaches the cluster.
- **NGINX install**: apply the controller manifest, then `kubectl wait` on the ingress-nginx namespace for the controller pod to be ready.
- **The flag**: edit the controller deployment and add `--enable-ssl-passthrough` to its arguments. Mahendra Bagul said at Conf42 Golang 2021: "This needs to be added as an argument to the ingress NgINX controller, otherwise your SSl pass through mechanism will not work." He adds that it was a major blocker when he first did this for real work.
- **Ingress annotations**: GRPC as the backend protocol, passing the client certificate to the upstream, a reference to the secret holding the certificates, and a TLS host that matches an `/etc/hosts` entry on the laptop.

Certificates come from two shell scripts in the repo: one generates the root CA, server and client CAs, certificates and chain with OpenSSL; the other recreates the namespace and loads them as Kubernetes secrets.

## What do the Go server and Node client do?

The contract is a small `employee.proto` in proto3: a `GetDetails` RPC that takes an employee id and returns id, email, first name and last name. The Go server uses protoc-generated code, builds a certificate pool from the mounted files, assembles a `tls.Config` and starts the gRPC server with those credentials. Inside `GetDetails` it first validates the client certificate, including its common name, and only then looks the employee up from the ConfigMap data.

The Node.js client loads the same proto with the grpc-js library, creates SSL credentials from the CA chain, client key and client certificate, and dials the Ingress host on 443. Ask for employee 2 and the record comes back from a pod in the KinD cluster.

## Who should watch

Go developers who need mTLS between services and want a local, reproducible environment to prove it before touching a shared cluster, and platform engineers wiring gRPC through NGINX Ingress for the first time. If you run a service mesh that handles mTLS for you, this is the manual version of what it hides.

## Related Conf42 talks

- Luis Cardoza Bird on [building a blockchain served over gRPC](https://www.conf42.com/Golang_2021_Luis_Cardoza_Bird_building_blockchains) at Conf42 Golang 2021.
- Matan Cohen on [Skaffold, Helm and local Kubernetes development](https://www.conf42.com/Golang_2021_Matan_Cohen_skaffold_helm_kubernetes_local_development) at Conf42 Golang 2021.
- Shane Utt on [Kubernetes ingress and the Gateway API](https://www.conf42.com/Cloud_Native_2023_Shane_Utt_beyondkubernetes_ingress_gateway_api) at Conf42 Cloud Native 2023.

[Watch Mahendra Bagul's talk](https://www.conf42.com/Golang_2021_Mahendra_Bagul_KinD_nGinx_Ingress_Controller_Secured_gRPC_server)

[Watch the talk on YouTube](https://youtu.be/1Jbmtdjxhjs).

## Watch the talk

[Play with KinD, nGinx Ingress Controller and Secured gRPC server](https://www.conf42.com/Golang_2021_Mahendra_Bagul_KinD_nGinx_Ingress_Controller_Secured_gRPC_server) at Conf42 Golang 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

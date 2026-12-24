# From loopback to Gateway API, Kubernetes networking without sidecars

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/cloud2023/kubernetes-gateway-api-vpc-lattice-sidecarless

In short: Federica Ciuffo (AWS) at Conf42 Cloud Native 2023 on how Kubernetes networking went from ingress to service mesh to Gateway API and VPC Lattice

Every step away from the monolith buys flexibility and sells you a networking problem. At Conf42 Cloud Native 2023, Federica Ciuffo, Senior Containers Specialist Solutions Architect at AWS, traced how Kubernetes application networking grew from CNIs and ingress controllers to sidecar service meshes and then to the Kubernetes Gateway API, ending with Amazon VPC Lattice as a Gateway API implementation that connects services across clusters and VPCs without sidecars.

It is a history-of-the-stack talk with an AWS destination. Lattice was in preview at the time, announced at re:Invent 2022.

## How did we get here?

Ciuffo walks up the ladder one rung at a time. In a monolith, components talk over loopback interfaces and a load balancer or proxy handles client traffic. Containerise the pieces and put them in Kubernetes, and pods talk through a CNI (Amazon VPC CNI, Cilium, Calico), while an ingress controller watches Ingress objects and creates, updates or deletes load balancers for you.

Then the pattern she sees at medium and large AWS customers: microservices spread across several clusters, VPCs and accounts, written in different languages, owned by small DevOps teams. Now you need connectivity and routing, visibility into service-to-service traffic, and security and compliance that don't depend on each team getting it right. One load balancer per service doesn't scale, and shared ingress only goes so far.

## What did the sidecar buy us?

The sidecar proxy pattern puts a proxy in every pod and sends all traffic through it, decoupling networking from application code. Her example: when the backend team ships a new version, the frontend team no longer has to change code to point at it; the proxy handles the switch. Logs come out in one consistent format because it is the same proxy everywhere.

Add a control plane for all those proxies and you have a service mesh (AWS App Mesh, Istio, Consul, Linkerd, Kong on her slide). The use cases she lists: weighted routing for blue/green and canary releases, retries, circuit breaking and rate limiting, allow lists, TLS at the proxy so application teams don't carry it, mutual TLS for service identity, tracing without touching application code, and multi-cluster active/active setups. Envoy, born at Lyft in 2016 and a CNCF graduated project, is the usual data plane, and Istio with Kiali is the common combo on EKS.

## What's still wrong with meshes?

Three things, per her slides. You have to deploy and maintain sidecars at scale. Meshes only cover container workloads, not AWS Lambda or plain Amazon EC2. And before you install one, you still need inter-VPC networking (transit gateways, peering) that isn't mapped to application or security needs.

## Gateway API: networking objects that match your org chart

The Kubernetes Gateway API, a SIG Network project, took the lessons from Ingress and split the job into objects: a GatewayClass formalises the type of load-balancing implementation, a Gateway requests a point where traffic enters and is translated to Kubernetes Services, and HTTPRoutes map requests from a Gateway to Services. "A nice feature to the Kubernetes Gateway API is that it is role oriented," Federica Ciuffo said at Conf42 Cloud Native 2023: infrastructure providers, cluster operators and application developers each own their layer. Implementations include Istio, NGINX, HAProxy and now Lattice.

## Where VPC Lattice fits

Amazon VPC Lattice is a layer 7 networking fabric across VPCs and accounts, with no sidecars and no proxies to manage, working across EC2, EKS, ECS and Lambda. Its pieces: a service network (a logical boundary across VPCs and accounts for common access and observability policies), services (units of application on any compute), a service directory, and IAM-based auth policies at the network or service level.

The AWS Gateway API controller maps the Kubernetes objects onto it. Apply a Gateway and the controller creates a service network and associates the VPCs of your EKS clusters, much like attaching them to a transit gateway. Apply an HTTPRoute and it creates Lattice services as targets, including services exported from one cluster and imported into another. The result is cross-cluster routing defined in Kubernetes YAML, without setting up transit gateways or peering, and without running a mesh.

## Who should watch

Platform engineers on EKS weighing a mesh against Gateway API, and anyone who needs the ingress-to-mesh-to-Gateway-API story in one sitting. If you are not on AWS, the first two thirds still stand on their own.

## Related Conf42 talks

- Shane Utt on [going beyond Kubernetes Ingress with Gateway API](https://www.conf42.com/Cloud_Native_2023_Shane_Utt_beyondkubernetes_ingress_gateway_api), also at Conf42 Cloud Native 2023.
- Rohit Ghumare on [whether a sidecarless service mesh is a dream or a reality](https://www.conf42.com/Platform_Engineering_2023_Rohit_Ghumare_sidecarless_service_mesh__is_it_a_dream_or_a_reality_).
- Rosemary Wang's [introduction to service mesh](https://www.conf42.com/Cloud_Native_2022_Rosemary_Wang_introduction_service_mesh) at Conf42 Cloud Native 2022.

[Watch Federica Ciuffo's talk](https://www.conf42.com/Cloud_Native_2023_Federica_Ciuffo_application_networking_kubernetes)

[Watch the talk on YouTube](https://youtu.be/ViJi1MYViP8).

## Watch the talk

[Application Networking on Kubernetes, where are we now?](https://www.conf42.com/Cloud_Native_2023_Federica_Ciuffo_application_networking_kubernetes) at Conf42 Cloud Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

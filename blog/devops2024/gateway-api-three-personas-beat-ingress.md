# Gateway API splits Ingress into three jobs, and that's the point

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/devops2024/gateway-api-three-personas-beat-ingress

In short: Gregorio Palama (Lutech) at Conf42 DevOps 2024 on why the Kubernetes Gateway API's three personas make it the right successor to Ingress

Ingress was designed for one person who owned everything: the TLS, the load balancer config and the routing rules, all in one resource. At Conf42 DevOps 2024, Gregorio Palama, Senior Cloud Engineer and DevOps at Lutech, gave a [Gateway API 101](https://www.conf42.com/DevOps_2024_Gregorio_Palama_k8s_gateway_api) arguing that the Kubernetes Gateway API's real upgrade is not new protocols but a permission model that matches how teams actually split the work.

It's an introduction, with a live demo on Google Kubernetes Engine and a short tour of the GAMMA initiative for mesh traffic.

## What is actually wrong with Ingress?

He reads the Ingress docs back to the audience and pulls out the limits. HTTP and HTTPS only, no other protocols. Everything in a single resource. And one persona in mind: the ingress owner, who carries infrastructure, TLS and routing configuration at once. IngressClass later added an infrastructure provider and cluster operator, but as a bolt-on; the API was never redesigned around them.

Extensibility is the other sore point. Anything the spec doesn't cover goes into annotations, and each controller invents its own. Move from one implementation to another and your annotations stay behind.

## Three personas, with names

The Gateway API, which reached general availability on October 31, 2023, starts from the people instead. The personas even get names: Ian, the infrastructure provider, who can work across multiple clusters; Chihiro, the cluster operator, who owns entry points and TLS; and Ana, the application developer, who owns routing rules. As he points out, each can be a whole team, and the application developer is the one who really knows how the routing should look.

The resources follow the same split:

- **GatewayClass**, cluster-scoped and handled by a single controller, roughly what IngressClass was.
- **Gateway**, a request for a specific load balancer config, which can limit which routes may attach to it (by kind and by namespace).
- **Routes**, the protocol-specific rules: HTTPRoute, TLSRoute, TCPRoute and UDPRoute, and GRPCRoute. TCP, UDP and gRPC were never on the Ingress menu.

His YAML examples step up from a plain route to a weighted split (one request in ten to `my-second-service`), header matching, and filters that add a header on the way through. Traffic splitting set by the application developer on the route itself, no service mesh required.

## The demo: two teams, one gateway

On GKE he picks the `gke-l7-global-external-managed` GatewayClass for a public IP and a managed load balancer, then creates two pods, two services, a gateway and a route. `/1` hits pod one, `/2` hits pod two, and the root path returns a fault filter abort because nothing claims it, which is exactly what you want.

A fourth route then sends 20% of `/3` traffic to service one and 80% to service two, and a few curls bear it out. The part worth pausing on: two separate HTTPRoutes attached to one Gateway. That's two microservice teams each owning their own routes while the cluster operator owns the entry point, and none of them editing the same file.

## Does it work for east-west traffic too?

That's GAMMA, Gateway API for Mesh Management and Administration. A route can take a Service as its parent instead of a Gateway, and a Service is treated as having a frontend (ClusterIP plus DNS) and a backend (its endpoint IPs). With no route attached, the call goes to the endpoints as usual. With a route attached and no matching path, the request is aborted. With a match, the route's rules apply.

On implementations at the time of the talk, he lists GKE and Kong as GA and Apache APISIX and Istio as beta.

## Should you rip out Ingress?

No, and he is careful about that. Ingress won't be deprecated; it just won't be extended. "The Gateway API permission model with the three personas is definitely better than the Ingress API one," Gregorio Palama said at Conf42 DevOps 2024. His summary: Ingress isn't evil, it has limits, and those limits aren't in the Gateway API.

## Who should watch

Anyone still running Ingress with a drawer full of controller-specific annotations, and platform teams deciding who owns what at the cluster edge. If you already run HTTPRoutes in production, the GAMMA section is the part you haven't seen before.

## Related Conf42 talks

- Yuri Bacciarini makes the same case from production in [Bye Kubernetes Ingress, Long Life to Gateway API](https://www.conf42.com/DevOps_2024_Yuri_Bacciarini_kubernetes_ingress_gateway_api), also at Conf42 DevOps 2024.
- Shane Utt on [going beyond Kubernetes Ingress with Gateway API](https://www.conf42.com/Cloud_Native_2023_Shane_Utt_beyondkubernetes_ingress_gateway_api) at Conf42 Cloud Native 2023.
- Wei Jin on [the Apache APISIX ingress](https://www.conf42.com/Cloud_Native_2022_Wei_Jin_apache_apisix_ingress) at Conf42 Cloud Native 2022.

[Watch the talk on YouTube](https://youtu.be/IsvPRHoMpt4).

## Watch the talk

[K8s Gateway API 101](https://www.conf42.com/DevOps_2024_Gregorio_Palama_k8s_gateway_api) at Conf42 DevOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

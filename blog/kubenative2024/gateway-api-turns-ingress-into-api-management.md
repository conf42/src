# Kubernetes Gateway API will make your API gateway boring, on purpose

Conf42 Blog, 2026-12-11. https://www.conf42.com/blog/kubenative2024/gateway-api-turns-ingress-into-api-management

In short: Pubudu Gunatilaka (WSO2) at Conf42 Kube Native 2024 on how the Gateway API moves security and traffic policy out of services and commoditises API gateways.

Remember when you cared whether a disk was FAT32 or NTFS? At Conf42 Kube Native 2024, Pubudu Gunatilaka, Senior Technical Lead at WSO2, argued that API gateways are heading the same way: the Kubernetes Gateway API standardises them into a commodity, and the real work moves up to API management and governance. On the way there he showed exactly where plain Ingress runs out and how HTTPRoute, custom backends and a single control plane pick up the slack.

The talk ends with WSO2 APK, WSO2's Gateway API implementation, but most of it is a clear, vendor-neutral explainer of Ingress versus the Gateway API.

## Where does Ingress run out?

Pubudu's running example is a movie ticketing system with order, payment, movie and theatre services behind an Ingress controller. Because Ingress does not provide security or rate limiting, every service implements them itself. Ingress handles host- and path-based routing; anything more, such as path rewrites, CORS, sessions or timeouts, goes into controller-specific annotations, which do not scale as the configuration grows.

His list of Ingress limits:

- HTTP and HTTPS only, with no native TCP, UDP or WebSocket support.
- Basic routing, with no traffic splitting or header-based routing.
- Not easily extensible without custom controllers.
- Minimal security, so mutual TLS needs extra configuration.
- No built-in metrics or traffic monitoring.
- No granular control over retries, timeouts or rate limiting.

## What does the Gateway API change?

The Gateway API, introduced by the Kubernetes community in 2019, splits responsibility across role-oriented custom resources. Infrastructure providers own the GatewayClass, cluster administrators own the Gateway, and application developers write HTTPRoutes for their APIs.

The side-by-side comparison makes the case. The Ingress for the order service needs an nginx annotation to rewrite /orders to /orderList. The equivalent HTTPRoute declares a hostname, a rule matching POST on /orders, a URLRewrite filter, a RequestHeaderModifier filter adding an x-order-id header, and a backendRef to the order service on port 9090. Filters are attached per rule, which is what lets them act as API policies: rate limiting, authentication, authorisation.

Extensibility was in the design from the start. When a backendRef is not enough, an implementation can define its own resource, such as a Backend with protocol, base path and a 20-second timeout, and the HTTPRoute simply references it. The same goes for filters. WSO2 APK uses this to add custom resources for backends, rate limiting, authentication and scopes. The net effect, in his framing, is that the gateway takes over security and traffic control and service developers get back to business logic.

## Why Envoy, and why a control plane?

After a short history of gateways, from protocol converters through hardware load balancers, application delivery controllers, SOAP and REST gateways to micro gateways and cloud gateways, Pubudu explained why Envoy became the default runtime for re-architected API gateways: it was built for cloud native environments, is open source, already powers many Ingress controllers, ships authentication, authorisation, rate limiting and response caching, supports REST and gRPC, and is extensible with native filters, Lua and Wasm.

The gateway is still only the data plane. A control plane holds the API management portals and sends instructions to data planes that can run in different clouds, regions or on-premises. Developers configure their gateways with Kubernetes custom resources, but subscriptions, applications and policies still come from the control plane, which is where governance is enforced. Because every implementation follows the same specification, one control plane can govern several different gateway implementations.

## Gateways become infrastructure

That leads to the closing claim. "You were worried about the file format of your file system that is FAT32 or NTFS", Pubudu said at Conf42 Kube Native 2024, and he expects API gateways to fade into the background the same way. What is left to compete on is API management proper: lifecycle, governance, marketplaces, versioning, productisation and insights, much of which, he noted, has to be redesigned to fit the cloud native ecosystem.

## Who should watch

Platform engineers still stacking Ingress annotations, and API product owners wondering where governance lives once routing is declared in Kubernetes. It is an architecture talk with YAML, not a hands-on demo.

## Related Conf42 talks

- Gregorio Palama on [the Kubernetes Gateway API](https://www.conf42.com/DevOps_2024_Gregorio_Palama_k8s_gateway_api) at Conf42 DevOps 2024.
- Shane Utt on [going beyond Ingress with the Gateway API](https://www.conf42.com/Cloud_Native_2023_Shane_Utt_beyondkubernetes_ingress_gateway_api) at Conf42 Cloud Native 2023.
- Roman Rastiehaiev's [API gateways comparison](https://www.conf42.com/Cloud_Native_2025_Roman_Rastiehaiev_api_gateways_comparison) at Conf42 Cloud Native 2025.

[Watch Pubudu Gunatilaka's talk](https://www.conf42.com/Kube_Native_2024_Pubudu_Gunatilaka_api_governance_kubernetes_api_management)

[Watch the talk on YouTube](https://youtu.be/m-C2dFqRIzw).

## Watch the talk

[Streamlining API Governance: Kubernetes Native API Management](https://www.conf42.com/Kube_Native_2024_Pubudu_Gunatilaka_api_governance_kubernetes_api_management) at Conf42 Kube Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

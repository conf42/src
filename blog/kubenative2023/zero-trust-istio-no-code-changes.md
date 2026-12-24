# Zero trust for microservices without touching a line of Java

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/kubenative2023/zero-trust-istio-no-code-changes

In short: Jonathan Vila (Sonar) at Conf42 Kube Native 2023 on zero trust for Kubernetes microservices with Istio, Keycloak tokens and no app code changes

Jonathan Vila, Java Champion and Developer Advocate at Sonar, made the case at Conf42 Kube Native 2023 that perimeter security fails the moment one service inside the cluster is compromised, and that you can fix it without rewriting the services. His demo takes two plain Quarkus REST services with zero security code, puts them in an Istio mesh, and ends with every call, external or internal, rejected unless it carries a valid Keycloak token, and egress blocked to everything except an allow list.

He is upfront that it is a simple introduction to zero trust architecture and that his way is not the only way. His stated goal is to spark curiosity, and the demo does the sparking.

## What is wrong with a secure front door?

He opens with the numbers on his first slide: more than 4,100 publicly disclosed data breaches in 2021, exposing 22 billion records. Then the classic setup: a gateway checks every user against the IAM system, and once you are past it, service A calls B, B calls the database, nobody asks again.

His analogy is an office building with security at the entrance and nowhere else. Badge in, and you can walk into almost any room. "But what if I leave the toilet window open?" Anyone who climbs through has the same run of the building. In cluster terms, the window is a CVE like Log4Shell: an attacker lands in service B, and because everything inside trusts everything else, B can now reach service C, its database and the other one too. He notes 866 CVEs in 2022 scored close to Log4Shell.

## What does zero trust actually require?

"So what we are going to do is to assume that everyone in the system could be an attacker," Jonathan Vila said at Conf42 Kube Native 2023. In practice that means:

- **Strong identity for every service**, and authentication on every call, internal included, via mutual TLS or tokens.
- **Know the whole architecture**, so your policies don't block legitimate traffic.
- **Explicit policies** on who can call whom. The product catalogue service never needs the salaries service, so it should not be able to reach it even if someone takes it over.
- **Egress control**: most services have no business calling the internet.

Doing that inside each application is expensive: TLS libraries in every service, legacy code you are afraid to touch, third-party software you have no source for, and a patching treadmill every time a TLS CVE lands.

## How does Istio do it without code changes?

Istio injects an Envoy sidecar into each pod and routes all traffic through it, so authentication, authorization, observability, canaries and rate limiting happen in the network layer. The application has no idea. istiod translates Istio's smaller config objects into Envoy's much hairier ones.

The demo, on a local cluster, runs in stages:

1. Two identical Quarkus services (endpoints hello and echo) answer curl from outside, from each other, and happily call the internet.
2. Label the default namespace for istio-injection and delete the pods; they come back with two containers each. Nothing is secured yet.
3. Apply a RequestAuthentication naming Keycloak as the JWT issuer for workloads labelled app: quarkus, plus an AuthorizationPolicy requiring a token. Now curl gets RBAC access denied, from outside and from inside a pod. Fetch a token from Keycloak, pass it in the Authorization header, and it works again.
4. Switch Istio's outbound traffic policy from ALLOW_ANY to REGISTRY_ONLY in the config map and add a ServiceEntry for google.com. From inside the pod, Google answers and Oracle doesn't.

Kiali, installed with Helm alongside Prometheus, then shows the denied calls on the service graph.

## What does it cost you?

He doesn't pretend a mesh is free. It adds a network layer that can break things when misconfigured, and the configuration surface is large. The upside: you can roll it out gradually (mTLS first, then tokens, then encryption, then who-talks-to-whom policies), and Envoy's filters, including custom ones written in WebAssembly, let you enrich or transform traffic without touching services.

## Who should watch?

Developers and platform engineers running JVM microservices on Kubernetes who have a gateway and a nagging feeling. The demo files are in his repository linked from the talk, which makes it an easy afternoon proof of concept.

## Related Conf42 talks

- Abdel Sghiouar on [Istio ambient mesh](https://www.conf42.com/Kube_Native_2023_Abdel_Sghiouar_ambient_mesh) at the same event, for the sidecar-free version of this setup.
- Gufran Mirza on [securing Kubernetes with Istio](https://www.conf42.com/DevSecOps_2023_Gufran_Mirza_securing_kubernetes_istio_service_mesh) at Conf42 DevSecOps 2023.
- Thibault Koechlin on [crowd power and zero trust architecture](https://www.conf42.com/Chaos_Engineering_2021_Thibault_Koechlin_crowd_power_internets_zero_trust_architecture) at Conf42 Chaos Engineering 2021.

[Watch Jonathan Vila's talk](https://www.conf42.com/Kube_Native_2023_Jonathan_Vila_secure_microservices_zerotrust_approach)

[Watch the talk on YouTube](https://youtu.be/wfBsTbfuU28).

## Watch the talk

[Don't Trust anyone... Secure your Microservices with ZeroTrust approach](https://www.conf42.com/Kube_Native_2023_Jonathan_Vila_secure_microservices_zerotrust_approach) at Conf42 Kube Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

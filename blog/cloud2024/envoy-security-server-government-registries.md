# An Envoy in front of every registry, and no restarts for policy

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/cloud2024/envoy-security-server-government-registries

In short: Manik Kashikar (Thoughtworks) at Conf42 Cloud Native 2024 on an Envoy-based service mesh securing data exchange between government building blocks

The hard part of a government's digital services is rarely one system. It is the birth registry, the ID card office and the patient records all needing to swap data securely and consistently. At Conf42 Cloud Native 2024, Manik Kashikar, Google Cloud Practice Lead at Thoughtworks, walks through a service mesh built on the Envoy proxy for exactly that case: an Envoy "security server" in front of every building block, fed access rules by a control plane at runtime.

It is a short talk: a primer on service mesh and Envoy, then one architecture for a European government initiative.

## What a service mesh takes off your services

The setup is the standard argument, made clearly. Without a mesh, every microservice has to know whom it calls, how, and at which endpoint, and every team rebuilds tracing, retries and authentication from scratch. With a mesh, a proxy next to each service handles routing and filtering from configuration. Manik lists what you get: distributed tracing across chains of internal and external calls, traffic management (load balancing, routing, retries), encryption, authentication and authorization, service discovery, circuit breaking and fault injection, and policy enforcement such as rate limiting and access control.

The slides add a fair caveat: Envoy is not the only option, and proxies such as NGINX and Traefik can do the job too.

## Envoy in four nouns

Envoy, originally built at Lyft and now part of the CNCF, works at layer 4 and layer 7. Its key selling point in the talk is that configuration changes don't need a restart, where traditional proxies would force one and cause downtime. To understand it, Manik says, you need four configuration concepts:

- **Listeners**: an IP and port waiting for HTTP, HTTPS or TCP traffic.
- **Routes**: a routing table that matches on path, headers and metadata to pick a cluster.
- **Clusters**: groups of upstream services, with a load-balancing algorithm across them.
- **Endpoints**: the individual instances, updated dynamically as they come and go.

Inbound traffic hits a listener, runs through the filter chain, gets routed to a cluster and lands on an endpoint. That model is worth having in your head before you read any Envoy YAML.

## The government use case

The problem: an initiative to give governments a reusable framework of interoperable digital components, so nobody rebuilds the same pieces for each country. The technical ask was a gateway for secure data exchange between building blocks over OpenAPI-based interfaces, with standardised data-sharing policies.

The design puts an Envoy proxy in front of each building block. "There will be one envoy proxy which we are calling as a security server," Manik Kashikar said at Conf42 Cloud Native 2024. It intercepts requests, evaluates access policy and returns a go or no-go. A control plane receives policy changes from a policy admin service, generates access rules and pushes them to the relevant proxies over the xDS protocol, so policies take effect at runtime with no restart. A separate authentication service sits in the data path and authenticates upstream and downstream services.

The proxies come in three deployment modes: an Envoy in front of classic applications on VMs, with routing forcing all traffic through it; a sidecar next to applications on Kubernetes; and an external-facing proxy for traffic to and from other security servers.

## Why this design

His justification is practical. Access rules are encoded in local proxy configuration, so enforcement saves network calls. Dynamic config means no restarts and higher availability. The same approach covers cloud-native workloads and VMs, supports HTTP/2 and gRPC, and brings logging, metrics and tracing for free.

## Who should watch

Architects weighing a mesh for a mixed estate of VMs and Kubernetes, especially in regulated or public-sector settings, and engineers who want a quick mental model of Envoy's configuration. It stays at the architecture level, with no configuration walkthrough or benchmarks.

## Related Conf42 talks

- Rosemary Wang (HashiCorp) with [a developer's introduction to service mesh](https://www.conf42.com/Cloud_Native_2022_Rosemary_Wang_introduction_service_mesh).
- Sandeep Bhat (Harness) on [developing a custom load balancer with Envoy](https://www.conf42.com/Golang_2024_Sandeep_Bhat_custom_load_balancer_envoy).
- Rohit Ghumare (Solo.io) on [whether a sidecar-less service mesh is real](https://www.conf42.com/Platform_Engineering_2023_Rohit_Ghumare_sidecarless_service_mesh__is_it_a_dream_or_a_reality_).

[Watch Manik Kashikar's talk](https://www.conf42.com/Cloud_Native_2024_Manik_Kashikar_architecting_resilient_microservices)

[Watch the talk on YouTube](https://youtu.be/m5n7SrYs_9I).

## Watch the talk

[Architecting Resilient Microservices: A Deep Dive into Building a Service Mesh with Envoy](https://www.conf42.com/Cloud_Native_2024_Manik_Kashikar_architecting_resilient_microservices) at Conf42 Cloud Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

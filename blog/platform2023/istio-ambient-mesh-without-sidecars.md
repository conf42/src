# Istio ambient mesh swaps a proxy per pod for a proxy per node

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/platform2023/istio-ambient-mesh-without-sidecars

In short: Rohit Ghumare (Solo.io) at Conf42 Platform Engineering 2023 on the cost and latency of sidecars and how Istio ambient mesh removes them

Every pod in a classic Istio mesh carries an extra Envoy container, and you pay for each one in CPU, memory and milliseconds. At Conf42 Platform Engineering 2023, Rohit Ghumare, Developer Advocate at Solo.io and Google Developer Expert for Google Cloud, explains why the sidecar became a tax and how Istio ambient mesh moves the data plane out of the pod.

This is an introductory, concept-level talk. If you have never quite understood what a mesh does or why ambient mode exists, it is a quick on-ramp.

## Why a service mesh at all?

Rohit starts with the questions every microservice estate eventually asks: how do you observe interactions between services, secure them, handle timeouts and failures, and control traffic? Before a mesh, developers wrote that operational code into the business logic. A mesh, in his slide's words, is a programmable framework to observe, secure and connect microservices. It handles service discovery and load balancing, mutual TLS between services, traffic shaping and shifting, intention-based access control, metrics and resilience features such as failover.

## What is wrong with sidecars?

In standard Istio, each application pod gets an Envoy proxy as a sidecar, and all L4 and L7 traffic goes through it. That is the data plane. The control plane, istiod, pushes configuration and policies, issues certificates and keeps track of the mesh, separate from the proxies.

Rohit names four costs. Operational complexity, especially in large enterprise deployments where a request hops through several gateways. Applications that have to be mesh-aware. Latency, because every call goes app to sidecar to sidecar to app. And plain cost: deploy the Bookinfo sample and count the extra container in every pod. Changing mesh settings also meant restarting pods.

## What does ambient mode change?

Ambient mesh is an open source contribution to Istio from Solo.io and Google, announced the year before the talk, that defines a sidecar-less data plane. It slices the layers. A per-node component handles L4 (the secure overlay, TCP routing and mutual TLS) by default, and L7 processing is added only where you ask for it with a policy. Rohit said at Conf42 Platform Engineering 2023: "Now you have the proxy for the entire node, right?"

He calls that per-node proxy ztunnel. Applications on the node talk through it, so L4 metrics and mTLS come for free, and you add L7 features like retries or failure handling by configuration. Because the proxy is decoupled from the application, adding a new app to the mesh or upgrading the mesh no longer means restarting your pods. He points to a Solo.io blog post on what ambient mesh means for your wallet for the CPU and memory savings, and to eBPF as the way to speed the data plane up inside the kernel.

On observability, the trade-off is honest: without sidecars you scrape application metrics plus what the node-level proxy provides, and one open question is whether that is enough for troubleshooting or whether BPF can fill the gaps.

## Who should watch

Platform engineers weighing a mesh for the first time, or teams already on sidecar Istio who want the reasoning for ambient mode before reading the docs. Expect diagrams, not benchmarks you can reproduce; for hands-on practice Rohit points to the free ambient mesh workshop and certification at Solo Academy.

## Related Conf42 talks

- Abdel Sghiouar's [introduction to ambient mesh](https://www.conf42.com/Kube_Native_2023_Abdel_Sghiouar_ambient_mesh) at Conf42 Kube Native 2023.
- Siddhartha Khare on [the road ahead for Istio observability](https://www.conf42.com/Platform_Engineering_2024_Siddhartha_Khare_istio_observability_road) at Conf42 Platform Engineering 2024.
- Rosemary Wang's [developer's introduction to service mesh](https://www.conf42.com/Cloud_Native_2022_Rosemary_Wang_introduction_service_mesh) at Conf42 Cloud Native 2022.

[Watch Rohit Ghumare's talk](https://www.conf42.com/Platform_Engineering_2023_Rohit_Ghumare_sidecarless_service_mesh__is_it_a_dream_or_a_reality_)

[Watch the talk on YouTube](https://youtu.be/FSWAgnhPUWE).

## Watch the talk

[Sidecar-less Service mesh, Is it a dream or a reality ?](https://www.conf42.com/Platform_Engineering_2023_Rohit_Ghumare_sidecarless_service_mesh__is_it_a_dream_or_a_reality_) at Conf42 Platform Engineering 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

# SpinKube runs WebAssembly apps on Kubernetes like regular pods

Conf42 Blog, 2026-12-05. https://www.conf42.com/blog/cloud2025/spinkube-webassembly-apps-on-kubernetes

In short: Mikkel Mork Hegnhoj of Fermyon at Conf42 Cloud Native 2025 demos SpinKube, running Spin WebAssembly apps in Kubernetes via a containerd shim, with KEDA scaling.

The OCI image for his demo app was a 12 MB WebAssembly binary, a 534-byte manifest and a 209-byte config, and nothing else. At Conf42 Cloud Native 2025, Mikkel Mork Hegnhoj, head of product and DevRel at Fermyon, introduced SpinKube, the open source project for running Spin WebAssembly applications inside Kubernetes, and showed it deploying, configuring and autoscaling like any other workload.

This is a vendor talk in the sense that Fermyon builds Spin and co-maintains SpinKube, but it stays on the open source projects. SpinKube is a collaboration between Microsoft, Liquid Reply, SUSE and Fermyon, and both Spin and SpinKube have been accepted into the CNCF sandbox.

## Four pieces under the hood

SpinKube has four parts:

- **Spin operator**: translates the Spin application model into Kubernetes deployments, pods and services through a SpinApp custom resource. Optional, but it adds cluster-wide settings such as an OpenTelemetry endpoint.
- **containerd-shim-spin**: the runtime. On each node, containerd hands Spin apps to this shim instead of the usual container runtime, which is part of how SpinKube gets higher density.
- **Runtime class manager**: configures containerd on nodes, including nodes added later by cluster autoscaling.
- **SpinKube plugin** for the Spin CLI: scaffolds the YAML and pushes apps to OCI registries.

Install is familiar: cert-manager, the runtime class manager, CRDs, then the operator from a Helm chart.

## The demo: TypeScript to pod in a few commands

Mikkel builds a TypeScript HTTP app from a Spin template on a local k3d cluster. `spin new`, `spin build` to compile to WebAssembly, `spin up` to test locally. Then `spin registry push` to the ephemeral ttl.sh registry, `spin kube scaffold` to generate a SpinApp YAML, and `kubectl apply`. Two replicas come up, a port-forward answers curl, and Jaeger shows a trace of the request executing the component.

He then adds a variable to the Spin manifest, overrides it locally with an environment variable, and sets it in the SpinApp YAML for the cluster. Config maps and secrets work as well, and the operator ends up injecting the value as an environment variable in the pod.

The last demo pairs SpinKube with KEDA. A scaled object watches a CPU-heavy SpinApp, scaling between one and 20 replicas at 50% CPU, and new pods appear as load arrives.

## Why WebAssembly in Kubernetes

Mikkel closes with four reasons:

- **Size.** Dependencies are compiled into the binary, and a Rust hello world can be a few hundred kilobytes.
- **Startup and density.** Components start in under a millisecond. Each request loads only the components it needs and unloads them after, so idle apps cost little more than the host runtime. That is where density comes from.
- **Sandboxing.** Components have no file system or outside memory access, and network endpoints must be granted explicitly in the manifest.
- **Portability.** One binary runs on x64 and ARM64, with no multi-arch images or separate pipelines, which helps when chasing cheap spot instances.

He also cited ZEISS running SpinKube on Azure Kubernetes Service in proofs of concept, cutting compute cost by 60% without trading away performance.

## Who should watch

Platform teams curious about WebAssembly workloads alongside containers, anyone running serverless-style HTTP functions on Kubernetes, and edge or ARM-heavy shops. If you want WebAssembly internals, Fermyon's own channel is where he points you.

## Related Conf42 talks

- Sohan Maheshwar's [Build a Serverless WebAssembly App in Python using Spin](https://www.conf42.com/Python_2024_Sohan_Maheshwar_serverless_webassembly_app_spin) covers the Spin developer side.
- Deepu K Sasidharan's [Go Containerless on Kubernetes with WebAssembly and Rust](https://www.conf42.com/Rustlang_2024_Deepu_K_Sasidharan_kubernetes_containerless_webassembly) takes the Rust route to the same cluster.
- Alex Casalboni's [From Cloud to Edge computing with WebAssembly](https://www.conf42.com/Golang_2025_Alex_Casalboni_cloud_edge_webassembly) moves WebAssembly to the edge.

[Watch Mikkel Mork Hegnhoj's talk](https://www.conf42.com/Cloud_Native_2025_Mikkel_Mork_Hegnhoj_kubernetes_architecture_extensions)

[Watch the talk on YouTube](https://youtu.be/wJhB12q1yOY).

## Watch the talk

[Introduction to SpinKube](https://www.conf42.com/Cloud_Native_2025_Mikkel_Mork_Hegnhoj_kubernetes_architecture_extensions) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

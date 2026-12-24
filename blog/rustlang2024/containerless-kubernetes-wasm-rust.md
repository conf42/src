# Containerless Kubernetes: Wasm modules next to your containers

Conf42 Blog, 2026-12-15. https://www.conf42.com/blog/rustlang2024/containerless-kubernetes-wasm-rust

In short: Deepu K Sasidharan (Auth0) at Conf42 Rustlang 2024 on running WebAssembly built in Rust on Kubernetes beside containers, with a WasmEdge demo

Can a Kubernetes pod run something that is not a container? At Conf42 Rustlang 2024, Deepu K Sasidharan, Staff Developer Advocate at Auth0, answers yes: compile your Rust to WebAssembly, push it to an OCI registry like any image, and let a Wasm runtime run it on your cluster. Then he does it on screen, including the bug he hit while preparing.

His position is not "containers are dead." It is that Wasm workloads will sit beside them for a while.

## Why containers are not the end of the story

Sasidharan starts with a refresher: images are layered file system snapshots, and high-level runtimes (containerd, Podman) call low-level OCI runtimes (runC, youki). The advantages are well known. The limits he names are less often said out loud: images are tied to an architecture and OS, containers still rely on many low-level OS primitives, and there is no fine-grained control of the security sandbox, so "There is no zero trust setup here."

## What WebAssembly brings

Wasm is a binary instruction format for a stack-based virtual machine, a compilation target that runs wherever a runtime exists. With WASI (the WebAssembly System Interface) it escapes the browser. His case for it on a cluster: near-native speed, near-zero cold starts, a capability-based security model that follows least privilege, and small, portable modules. On startup he is blunt: "A Wasm binary will finish execution before a Docker image is initialized," Sasidharan said at Conf42 Rustlang 2024.

He also cites Docker co-founder Solomon Hykes on the idea that, had Wasm and WASI existed earlier, Docker might never have been needed.

## The honest list of rough edges

This is the section worth the price of admission. You cannot take an existing app, write one file and get a Wasm binary the way you can with a Dockerfile: the language and every library must compile to Wasm. Resource isolation is not standardized. Networking is at phase three of the standardization process, HTTP works in most runtimes but HTTPS is tricky, and multithreading is still in the works, so for now you get a Node.js-style asynchronous model. WASI is young, and Wasm on Kubernetes is younger.

## Three ways to run Wasm on Kubernetes

1. Package the module in a lightweight Linux container image. Easiest start, but you still run inside a container, so you lose much of the benefit.
2. Use containerd with crun, where the low-level OCI runtime integrates a Wasm runtime and the shim decides between a standard container and a Wasm module.
3. Use runwasi, a containerd sub-project that provides a shim talking directly to runtimes such as WasmEdge or Spin, bypassing the OCI runtime. He calls this the most performant route.

Normal containers keep running through the OCI runtime, while Wasm workloads go to the Wasm runtime. Wasm binaries are first-class OCI artifacts, so any OCI-compliant registry takes them.

## Rust is the natural language for it

Sasidharan's answer is partly taste, and he says so: "In my opinion, Rust is the best language to write anything in WebAssembly." His reasons are first-class Wasm support, no embedded runtime or garbage collector in the binary, and good tooling. He also notes that much of the Wasm tooling used on Kubernetes (Wasmtime, Spin, Wasmer, Slight) is itself written in Rust.

## The demo, and the DNS bug

He shows a small Rust web app, built with Warp and the WASI versions of Tokio, that returns a random English word. He builds it for the wasm32-wasi target, runs it locally with WasmEdge, builds an OCI image with Buildah and pushes it to Docker Hub. Then he creates a kind cluster, installs WasmEdge support with the KWasm daemon set, and deploys two replicas using a runtime class for WasmEdge. A request through the service answers from a Wasm workload.

The most useful moment is the confession at the end: his first demo, a weather app, could not resolve DNS from the cluster. "So that's a bug in WasmEdge, apparently," he said, and his conclusion is that it is "still not at a state where you can blindly go and build and deploy" everything as Wasm.

## Who should watch

- Platform engineers who want to see what a Wasm shim on containerd looks like in practice.
- Rust developers curious about targets beyond Linux binaries.
- Anyone evaluating serverless runtimes who cares about cold starts.

Skip it if you need production guidance for HTTPS-heavy or multithreaded services, since the talk itself says those are not ready.

## Pair it with

Another Rust talk with the same adopt-it-piece-by-piece spirit is [Karan Khanna's talk on Gen-AI with Rust](https://www.conf42.com/Rustlang_2024_Karan_Khanna_genai_scalable_systems_ai).

[Watch Deepu K Sasidharan's talk](https://www.conf42.com/Rustlang_2024_Deepu_K_Sasidharan_kubernetes_containerless_webassembly) on the Conf42 site, or on YouTube below.

[Watch the talk on YouTube](https://youtu.be/Y1nGTjsjGPY).

## Watch the talk

[Go Containerless on Kubernetes with WebAssembly and Rust](https://www.conf42.com/Rustlang_2024_Deepu_K_Sasidharan_kubernetes_containerless_webassembly) at Conf42 Rustlang 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

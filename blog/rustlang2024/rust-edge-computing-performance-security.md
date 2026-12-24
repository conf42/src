# Rust at the edge: why memory safety matters when every node is a target

Conf42 Blog, 2026-12-15. https://www.conf42.com/blog/rustlang2024/rust-edge-computing-performance-security

In short: Venukumar Chirlawar (Amazon) at Conf42 Rustlang 2024 on Rust for edge computing: smaller attack surface, safe concurrency, rustls, and WebAssembly.

Every edge device you deploy is one more place to be attacked, and most of the classic ways in are memory bugs. At Conf42 Rustlang 2024, Venukumar Chirlawar, a senior software development engineer at Amazon, argues that this is exactly where Rust earns its place: it removes whole classes of vulnerabilities at compile time, on hardware where you cannot afford a garbage collector or a heavy runtime.

It is a broad, introductory talk. He starts from what edge computing is, introduces Rust for people who have not met it, then ties the two together with two short code examples and three industry case studies.

## Why does the edge raise the security stakes?

His definition: edge computing brings computation and data storage closer to sensors, devices and users, rather than relying only on centralised cloud data centres. That cuts latency and bandwidth, and he gives the usual examples: IoT, autonomous vehicles, wearables, smart cities, and a content delivery example where a streaming service serves video from a nearby server.

The security catch is his main point. "Firstly, the decentralized nature of edge computing significantly increases the attack surface." More nodes mean more entry points, and data processed at the edge may not get the same protocols as data in a central cloud. Traditional cloud security, designed for centralised systems, may not be sufficient, so he looks to the language itself.

## What Rust gives you on constrained hardware

He presents Rust as built on three principles: safety, concurrency and performance. Memory safety comes without a garbage collector, which rules out null pointer dereferencing and buffer overflows. Ownership and borrowing eliminate data races at compile time. And zero-cost abstractions mean high-level code runs as efficiently as low-level code.

On a chart he shows, buffer overflows account for 35% of vulnerabilities, data races for 25% and null pointers for 20%. He does not give a source on the recording, so treat those as his illustration, not a survey result.

His C++ and Go comparisons are deliberately simple. Against C++: "Rust ownership system ensures safe concurrency, whereas C++ requires manual synchronization, which can lead to errors." Against Go: Rust offers memory safety without a garbage collector, Go uses one, which can add latency, but Go is simpler for concurrency with goroutines. Go excels at server-side applications, he says, whereas Rust is preferred for system-level and performance-critical work.

## The edge-specific toolbox

The practical middle of the talk is a short list of things you would actually reach for:

- **WebAssembly.** "Rust's ability to compile to WebAssembly allows for efficient execution on edge devices."
- **Tokio**, the async runtime, for concurrent edge applications.
- **rustls** for TLS connections, and the **ring** library for encryption and integrity checks, so data is protected before it crosses the network.
- **Firmware** for IoT devices, where the small footprint and safety matter.

## Two code examples

The first shows ownership and mutable borrowing: a mutable vector of integers is modified in a loop while being summed, and the compiler would reject an attempt to push to the vector during the borrow, preventing undefined behaviour and segmentation faults. The second simulates several edge devices collecting sensor data on threads, using `Arc` to share the data and `Mutex` so only one thread modifies it at a time, ending with a consistent printed result.

They are small and illustrative, intended for people new to Rust, not production patterns.

## Case studies

He names three: Dropbox, which rewrote performance-critical parts of its infrastructure in Rust; Mozilla, which built the Servo web engine; and Cloudflare, which uses Rust in its edge platform. The takeaway he offers is that Rust has "significantly reduced common vulnerabilities like data races, buffer overflows", though the talk gives no figures for these cases.

## Who should watch

Watch it if you build for IoT or edge platforms and want a security-centred argument for Rust, or if you are choosing between Rust, C++ and Go and want a first-pass comparison. It is a good briefing for a team that has heard about Rust and needs the pitch in 20 minutes.

Skip it if you want benchmarks or deployment detail. The performance and vulnerability charts are directional, and there are no measured results from his own systems.

Related Conf42 talks at the same event: [Go Containerless on Kubernetes with WebAssembly and Rust](https://www.conf42.com/Rustlang_2024_Deepu_K_Sasidharan_kubernetes_containerless_webassembly) by Deepu K Sasidharan of Auth0, [Using Rust and WASM](https://www.conf42.com/Rustlang_2024_Andrey_Makarov_wasm_assembly_code_web) by Andrey Makarov, and [Building Adaptive Web Components with Rust](https://www.conf42.com/Rustlang_2024_Nitish_Mehrotra_web_adaptive_components_design) by Nitish Mehrotra of Meta.

[Watch Venukumar Chirlawar's talk](https://www.conf42.com/Rustlang_2024_Venukumar_Chirlawar_edge_computing_security) from [Conf42 Rustlang 2024](https://www.conf42.com/rustlang2024).

[Watch the talk on YouTube](https://youtu.be/7OC86296Vls).

## Watch the talk

[Rust in Edge Computing: Enhancing Performance and Security](https://www.conf42.com/Rustlang_2024_Venukumar_Chirlawar_edge_computing_security) at Conf42 Rustlang 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

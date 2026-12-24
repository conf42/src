# Feed your eBPF counters to a clustering model and let it judge

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/sre2021/ebpf-data-meets-clustering

In short: Sujith Samuel (Ericsson) at Conf42 Site Reliability Engineering 2021 on clustering eBPF data to tell healthy system behaviour from bad, starting at XDP

eBPF already tells you how many times a file was opened or which IP sent a packet. Sujith Samuel, Principal Software Engineer at Ericsson, asks what happens if you stop just graphing those numbers and hand them to a clustering model instead. At Conf42 Site Reliability Engineering 2021 he sketches the idea: eBPF programs generate data points about system behaviour, a model trained on labelled examples groups them into healthy and unhealthy clusters, and a time series check on top flags when traffic is drifting towards trouble, such as an incoming DDoS.

Set expectations accordingly. This is a concept talk with an eBPF primer, not a results talk: no model, accuracy figures or production numbers are shown. The eBPF half is concrete; the machine learning half is a proposal.

## eBPF in four sentences

eBPF programs are event driven: they run when the kernel or an application passes a hook point such as a system call, a function entry or exit, a kernel tracepoint or a network event. You write the program, compile it to bytecode, and the verifier rejects anything that could step out of bounds, because the code runs in the kernel. Programs pass data back to user space through maps. His example counts how many times the kernel function behind execve is entered: a kprobe looks up a counter in a map, increments it and writes it back.

## Where does the clustering come in?

The machine learning part starts with the Iris dataset, the first clustering example most of us met: plot sepal and petal measurements and similar flowers land close together. Swap petals for system signals (network calls, file opens, database reads) and you have the pitch. Sujith Samuel said at Conf42 Site Reliability Engineering 2021: "So EBPF can help us understand the basic characteristics of a system behaving right now."

The workflow he proposes:

- eBPF generates the data points.
- You label an initial set as positive or negative behaviour.
- A clustering model learns the boundary between good and bad.
- In production, live eBPF data runs through the model to classify behaviour in real time.

Because scoring every packet makes no sense at volume, a time series algorithm on top looks for a gradual build-up of abnormal requests, which is how you might spot a denial-of-service attack before it lands.

## Why start at XDP?

His worked use case is network traffic. XDP (express data path) is the earliest point where the kernel can intercept a packet, before socket buffers are allocated. An eBPF program attached there writes packet details such as source IP, bytes and time into a map; a user space program reads the map and pushes the data to a store such as Redis, where the clustering system decides whether the request belongs to a normal cluster.

The same hook can act, not just observe. Keep a list of known malicious IPs in a BPF map, and the program returns XDP_DROP for matches, XDP_TX to bounce a packet out without climbing the stack, or XDP_PASS to let it continue. Updating the blocklist means updating the map, and the filter picks it up dynamically. Dropping traffic before the kernel spends memory on it is the cheapest firewall you'll run, and he says it is a use case his team is exploring across their systems.

## Cilium and Pixie already do the collecting

For observability today he points to two open source tools built on eBPF. Cilium hooks network events at the NIC and kernel, tracks pod traffic through ring buffers, and exposes it through the Hubble API, CLI and UI, alongside load balancing, network policy and bandwidth management. Pixie runs Pixie Edge Modules as daemons on every node, collects metrics, events, traces and logs, and lets you query them with Pixie scripts that return JSON. He says his team uses both, and their fundamentals, for the observability side of their SRE work.

Other use cases he lists: catching performance degradation (fewer database reads than the expected minimum), checking for malicious traffic, and preventive maintenance when an API's mix of GET and PUT calls stops matching what is expected.

## Who should watch

SREs who know eBPF by reputation and want a quick primer with a networking example, and anyone toying with anomaly detection on kernel-level signals. If you want a finished ML pipeline, this is the whiteboard version.

## Related Conf42 talks

- Shahar Azulay on [Kubernetes observability with eBPF](https://www.conf42.com/Cloud_Native_2023_Shahar_Azulay_kubernetes_observability_ebpf).
- Sooter Saalu on [writing your own eBPF programs](https://www.conf42.com/Observability_2025_Sooter_Saalu_writing_programs_ebpf).
- Pranshu Srivastava on [Cilium and eBPF networking](https://www.conf42.com/Golang_2025_Pranshu_Srivastava_cilium_ebpf_networking).

[Watch Sujith Samuel's talk](https://www.conf42.com/Site_Reliability_Engineering_2021_Sujith_Samuel_System_State_Clustering_eBPF_data)

[Watch the talk on YouTube](https://youtu.be/TDI_TiqBgRc).

## Watch the talk

[System State Clustering using eBPF data](https://www.conf42.com/Site_Reliability_Engineering_2021_Sujith_Samuel_System_State_Clustering_eBPF_data) at Conf42 Site Reliability Engineering 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

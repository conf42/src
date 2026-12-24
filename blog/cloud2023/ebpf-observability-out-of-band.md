# Observability eats 20-30% of the cloud bill, eBPF wants it back

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/cloud2023/ebpf-observability-out-of-band

In short: Shahar Azulay (groundcover) at Conf42 Cloud Native 2023 on eBPF observability for Kubernetes, collected out of band and processed where the data lives

Observability now costs teams something like 20 to 30% of what they pay their cloud provider, a figure his slides credit to Charity Majors of Honeycomb. At Conf42 Cloud Native 2023, Shahar Azulay, co-founder and CEO of groundcover, argues that the cause is architectural: SDK instrumentation tied to the dev cycle, raw data shipped to a vendor, and pricing by volume. His proposed fix is eBPF, collecting data out of band from the kernel and boiling it down on the node before anything is stored.

It is a vendor talk, and the second half is groundcover's design, but the diagnosis is worth hearing whichever tool you run.

## How did observability get this expensive?

"That's unheard of, and I think most teams are even not aware of it," Shahar Azulay said at Conf42 Cloud Native 2023 about that 20-30% figure. Worse than the size is the unpredictability. Volume-based pricing assumes you know how many log lines and gigabytes you will ingest next month, and one engineer's cardinality mistake can raise the bill by 30%.

Cloud native made it worse. He cites an O'Reilly report showing observability data growing faster than business data, and a 2022 Kong survey putting the average company at 184 microservices. Following one customer request now means tracing dozens of components, each producing its own logs and spans.

## Why the dev cycle is the bottleneck

Observability was designed to be part of development: developers add an SDK, decide what to measure, and build their dashboards. That works for one team. In a company where the data science team writes Python, the web team Node.js and the backend Go, nobody is asking whether all that data is needed, and the SRE who gets woken up at night cannot force a team maintaining legacy code to instrument it. Blind spots and surprise costs follow.

He adds two more problems with legacy tools: harder organisational alignment, and privacy, since logs and traces that may contain PII leave your Kubernetes cluster for the vendor's storage. Adoption shows the gap: a DevOps Pulse 2022 survey on his slides has 67% of teams on logs, against 22% using APM.

## What eBPF changes

eBPF runs sandboxed programs inside the Linux kernel. Azulay quotes Brendan Gregg's comparison: eBPF does to Linux what JavaScript does to HTML. Instead of waiting years for a feature to go through the kernel community and into distributions, you load a program from user space, the verifier checks it is bounded and safe, it is JIT-compiled to machine code, and maps carry data back to user space. BPF dates to 1993, eBPF to 2014 (the year Kubernetes was born), and kernel 4.14 in 2017 is where the observability features matured.

Why bother with the kernel? Efficiency, compared with SDK overhead that is hard to even measure. Safety, since the program cannot crash your application the way a bad SDK or kernel module can. And coverage: a Kubernetes node can host 150 containers, and eBPF sees all of them out of band without touching a single runtime or image. That hands the SRE a uniform approach they can roll out alone, without convincing every team first.

## Process the data where it lives

His second target is the centralised architecture: ship everything to the vendor, let it compute insights there. It brings random sampling (keep half a percent, and hope the one-in-10,000 bug is in it), raw storage (why store every span just so the vendor can compute a P50 latency?), and rigid collection that records the same detail for 10,000 healthy 200s as for one 500.

groundcover's answer is span-based metrics computed in the eBPF agent on the host, plus variant-depth capturing: full payload and logs for a failed request, CPU usage and other requests to the server for a P95 latency event, and about a 1% sample of normal traffic. Data is stored in your own cloud account, while groundcover runs the control plane and the UI as SaaS, so logs and traces never leave your environment.

## Who should watch

SREs and platform leads staring at an APM invoice, and anyone who wants a quick primer on why eBPF matters for observability. Expect a product pitch at the end, and no code.

## Related Conf42 talks

- Nikolay Sivko on [zero-instrumentation observability with eBPF](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Nikolay_Sivko_zeroinstrumentation_observability_ebpf).
- Yonatan Goldschmidt on [low-overhead application profiling with eBPF](https://www.conf42.com/Python_2022_Yonatan_Goldschmidt_low_overhead_application_profiling_using_ebpf).
- Thomas Labarussias on [protecting applications with Falco and eBPF](https://www.conf42.com/Observability_2023_Thomas_Labarussias_falco_ebpf_protect_applications).

[Watch Shahar Azulay's talk](https://www.conf42.com/Cloud_Native_2023_Shahar_Azulay_kubernetes_observability_ebpf)

[Watch the talk on YouTube](https://youtu.be/gQitXDkq5oc).

## Watch the talk

[True Kubernetes Observability with eBPF](https://www.conf42.com/Cloud_Native_2023_Shahar_Azulay_kubernetes_observability_ebpf) at Conf42 Cloud Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

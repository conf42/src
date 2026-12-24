# Read TLS traffic before it's encrypted, with eBPF uprobes and Go

Conf42 Blog, 2026-12-01. https://www.conf42.com/blog/golang2025/read-tls-plaintext-with-ebpf-and-go

In short: Pranshu Srivastava of Cloudera at Conf42 Golang 2025 on writing eBPF user space code in Go with cilium/ebpf, and probing OpenSSL to see plaintext.

If you probe the `send` system call to watch an app's HTTPS traffic, all you get is ciphertext. At Conf42 Golang 2025, [Pranshu Srivastava](https://www.conf42.com/Golang_2025_Pranshu_Srivastava_cilium_ebpf_networking), Software Engineer at Cloudera, showed the fix: attach uprobes to OpenSSL's read and write functions instead, and write the user space side in Go with Cilium's eBPF library. It is a first-steps talk aimed at people who want eBPF without writing their user space code in Rust.

## eBPF in one paragraph

Pranshu's working definition: eBPF lets you attach your own functions to system calls and other hooks, so when an application calls them, your code runs too, with access to the arguments and data structures. It grew out of classic BPF, which could only filter packets. The selling point is overhead: probes are small and attach efficiently, so you can observe a busy application without slowing it down.

The kernel-side program collects the data; something in user space has to load it, attach it and read the results. That is where the choice of library comes in.

## Why Go and Cilium, not Rust or Python

His team picked the cilium/ebpf library for three reasons: the rest of their application was already Go, Go is a good language for observability tooling, and the Cilium project has active maintainers and a helpful community, which he says sped up their development noticeably.

He is fair to the alternatives. Aya in Rust gives you stronger memory safety, but with a steeper learning curve and less support, and eBPF itself is young enough that documentation is thin everywhere. BCC gives Python the libraries it needs. For the kernel side he compares BCC with libbpf: BCC compiles the eBPF program each time it runs, so the source has to ship with your project, while libbpf follows compile once, run everywhere, so you build once and carry only the object files. That was a deciding factor for them.

## Probe the library, not the syscall

The heart of the talk is a diagram borrowed from Pixie. An application making an HTTPS call hands its data to OpenSSL, which encrypts it inside `SSL_write` and decrypts inside `SSL_read`, and only then do the bytes reach `send` and `recv`. Probe the syscalls and you see gibberish. Probe the library functions and you see the plaintext.

Because OpenSSL lives in user space, these are uprobes, not kprobes. Pranshu attaches one probe at the entry and one at the exit of both `SSL_write` and `SSL_read` in the system's libssl, stores data in a hash map keyed by thread group ID, and submits events for the Go tracer to poll in a loop.

## The demo

He then runs Pixie's demo: a client and server exchange secrets over a TLS connection. He starts both, notes the PID, points the tracer at it, and the probes attach. The client's and the server's secrets appear in the tracer output in clear text, matching what the apps logged.

It is a tidy illustration of why eBPF-based observability tools can see inside encrypted traffic without touching application code, and also a reminder that root on a host means seeing everything on it.

## Who should watch

Go developers curious about eBPF who want a concrete first project, and SREs wondering how tools like Pixie see HTTPS payloads. Experienced eBPF authors will know the uprobe trick, though the library comparison is a handy summary.

## Related Conf42 talks

- [Writing Custom eBPF Programs for Observability: What You Need to Know](https://www.conf42.com/Observability_2025_Sooter_Saalu_writing_programs_ebpf) by Sooter Saalu, the next step after your first probe.
- [How Kernel Programming Escaped the Kernel](https://www.conf42.com/Observability_2026_Anais_Dotis_ebpf_linux_networking) by Anais Dotis, on how eBPF reached networking and beyond.
- [Zero-instrumentation observability based on eBPF](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Nikolay_Sivko_zeroinstrumentation_observability_ebpf) by Nikolay Sivko, the production version of the idea.

[Watch Pranshu Srivastava's talk](https://www.conf42.com/Golang_2025_Pranshu_Srivastava_cilium_ebpf_networking).

[Watch the talk on YouTube](https://youtu.be/kLR6hdQqmPg).

## Watch the talk

[The Power of Cilium For eBPF](https://www.conf42.com/Golang_2025_Pranshu_Srivastava_cilium_ebpf_networking) at Conf42 Golang 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

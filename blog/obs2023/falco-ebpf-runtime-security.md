# Image scanning stops at deploy time. Falco watches the syscalls after

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/obs2023/falco-ebpf-runtime-security

In short: Thomas Labarussias (Sysdig) at Conf42 Observability 2023 on runtime security with Falco, eBPF and Falcosidekick, from syscall to alert to automated reaction

You scan your images and enforce admission policies, and then a container in production spawns a shell, installs curl and pokes the Kubernetes API. At Conf42 Observability 2023, Thomas Labarussias, OSS and Ecosystem Advocate at Sysdig (the company that created Falco), showed how Falco catches that in real time by watching system calls through an eBPF probe, and how Falcosidekick turns its alerts into notifications and automated reactions.

Thomas was an SRE for over eight years and created Falcosidekick and its UI, so this is a tour from someone who built half the ecosystem.

## What is runtime security, exactly?

His definition: all the tools and procedures you put in place to secure an application, containerised or not, during its lifetime in production. That's different from image scanning in CI and from admission policies with tools like Gatekeeper. It is about what the application does while it serves real traffic.

The signal is the syscall, the kernel's API: every process creation, network connection and file read or write goes through one (glibc or musl being the SDK in his analogy). Falco, a CNCF incubation-level project with 5.8k GitHub stars and 60M+ pulls at the time, reads those syscalls and matches them against rules.

## Why eBPF?

eBPF runs programs inside the Linux kernel without changing kernel code or loading a module. Probes attach to hooks (syscalls, file system, network, or custom ones), and before anything runs the kernel checks it. "All the code you write for your EBPF probe will be verified by the Linux kernel," Thomas Labarussias said at Conf42 Observability 2023. The verifier rejects infinite loops and anything that could hurt stability or performance; approved code is compiled to bytecode and runs in a sandbox. A new CO-RE (compile once, run everywhere) probe was in development, so one build would serve any kernel from 5.8 onwards instead of one per kernel version.

## How does a rule fire?

Only the probe lives in kernel space. Falco itself runs in user space with fewer privileges, on two libraries: libscap reads syscall events from the driver's ring buffer, and libsinsp enriches them with machine state (container ID and name, pod name, namespace, labels), filters them and extracts fields for the rules.

Rules are YAML, readable even without a Linux background. The classic `Terminal shell in container` rule combines macros: `spawned_process` (`evt.type in (execve, execveat)`), `container` (`container.id != host`) and `shell_procs` (`proc.name` in a list of shells from ash to zsh). The output template fills in `%user.name`, `%proc.cmdline` and `%container.id`; each rule has a priority and tags, including MITRE ATT&CK technique IDs. The default ruleset ships around 70 rules covering privilege escalation, sensitive file access, shells, SSH binaries, binary mutation and symlinks, some disabled by default because they're noisy until you add your own exceptions. Lists, macros and rules can all be overridden or appended.

## From alert to action

Falco detects; Falcosidekick notifies. It forwards alerts to chat, Elasticsearch or Loki, Kafka, NATS or Pub/Sub, on-call tools (PagerDuty, Opsgenie, Grafana OnCall), S3-style storage, and exposes a Prometheus endpoint for alert stats. Falco runs as one instance per node, all feeding a single Falcosidekick, which can for instance send everything to Elasticsearch but page only on alerts above critical. Route alerts into Lambda, OpenFaaS, Knative, Argo Workflows or Tekton and you get reaction: terminate the pod, apply a network policy to isolate it, scale a group.

Falco has also grown past syscalls. Plugins (shared libraries in user space) bring in Kubernetes audit logs, AWS CloudTrail, GitHub webhooks, Docker events and Nomad events, the last built with HashiCorp. falcoctl installs plugins and rules and keeps them updated. "It means right now with Falco you can protect all stages from the development to the production," he said.

## The demo

A two-node cluster runs Falco as a DaemonSet (one pod per node), plus Falcosidekick, its UI with Redis storage, and a separate Falco with the EKS plugin. Thomas plays the attacker inside a pod: opening a shell, installing curl, trying the Kubernetes API (blocked, but detected) and opening a file under /etc for writing. Each is flagged instantly with user, namespace, pod, image and command line, and the Falcosidekick UI shows them with filters and charts, alongside the audit-log event for the exec. Getting started is one Helm install with Falcosidekick, its UI and the eBPF driver enabled; he says it's running in less than two minutes.

## Who should watch

Platform and security engineers running Kubernetes who have build-time controls but nothing watching production, and SREs curious how eBPF-based detection works under the hood. A good first talk on Falco.

## Related Conf42 talks

- Aleksandra Drobnjak on [Kubernetes threat detection with Falcosidekick](https://www.conf42.com/Kube_Native_2024_Aleksandra_Drobnjak_kubernetes_security_falcosidekick_threat_detection) at Conf42 Kube Native 2024.
- Shahar Azulay on [Kubernetes observability with eBPF](https://www.conf42.com/Cloud_Native_2023_Shahar_Azulay_kubernetes_observability_ebpf) at Conf42 Cloud Native 2023.
- Sooter Saalu on [writing eBPF programs](https://www.conf42.com/Observability_2025_Sooter_Saalu_writing_programs_ebpf) at Conf42 Observability 2025.

[Watch Thomas Labarussias's talk](https://www.conf42.com/Observability_2023_Thomas_Labarussias_falco_ebpf_protect_applications)

[Watch the talk on YouTube](https://youtu.be/m6rEiKAkWK8).

## Watch the talk

[Use Falco and eBPF to protect your applications](https://www.conf42.com/Observability_2023_Thomas_Labarussias_falco_ebpf_protect_applications) at Conf42 Observability 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

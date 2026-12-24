# Your NetworkPolicy does nothing until your CNI says so

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/cloud2023/kubernetes-network-policy-calico-private-registry

In short: Reza Ramezanpour (Tigera) at Conf42 Cloud Native 2023 on securing Kubernetes with small images, private registries, Calico policies and monitoring

A Kubernetes NetworkPolicy is a polite request. At Conf42 Cloud Native 2023, Reza Ramezanpour, Developer Advocate at Tigera, walks from the container image to the cluster network to monitoring, and builds a locked-down three-node lab on camera: images from a private registry, a default-deny policy, and Prometheus metrics that are off until you turn them on. The core lesson is that each layer has a default that works against you.

It is an introductory talk with a long demo, and it is Calico-centric, since Ramezanpour works on Project Calico. The title promises ten best practices; the talk delivers them as themes rather than a numbered list.

## What does Calico actually bring?

Ramezanpour opens with the project: an open source networking and network security layer for containers, VMs and host workloads, on x86 and ARM64, with four pluggable data planes. The standard one uses iptables; the eBPF one can replace kube-proxy entirely, preserve source IPs and do direct server return; a Windows data plane builds on Microsoft HNS; and VPP was in beta at the time. The project counted 9,000+ Slack members, 550+ contributors and over 2,000,000 nodes running Calico every day.

## Start with the image: smaller is safer

The container section has three rules: put the application in an image, include as little as possible, and scan it. The demo makes this concrete. He compiles the same hello world application twice, once on `ubuntu:latest` and once on `scratch`, then scans both with the Tigera image scanner. The Ubuntu image comes back with two vulnerabilities in a program that prints one line. The scratch image has none, because it contains nothing he didn't put there, and it is much smaller too.

Then registries. Public ones are convenient and cheap; private ones give the control that banks and government agencies need for compliance and data protection. Most manifests on the internet point at a public registry (the Tigera operator manifest pulls from quay.io), so the demo mirrors every Calico component, and later the node exporter image, into a private registry on another Multipass VM. The Calico Installation resource has a `registry` field that redirects the whole install there, and a `describe` on a Calico pod proves the image came from the private side.

## Who enforces the policy?

Here is the trap in plain Kubernetes. "Kubernetes doesn't enforce these policies on its own, and it delegates the responsibility to the CNI plugins," Reza Ramezanpour said at Conf42 Cloud Native 2023. Pick a CNI without policy support and your carefully written YAML is decoration.

Even with enforcement, the built-in resource has gaps he lists: no explicit action attribute (allow or deny is implied), no node-specific policies, and nothing that applies to the cluster as a whole. Calico adds its own NetworkPolicy (namespaced), GlobalNetworkPolicy (cluster-wide) and host endpoint policies that cover non-namespaced things such as host processes and network interfaces. Segmentation, in his framing, combines namespaces, labels, security policies and RBAC, so a compromised pod can't wander laterally.

In the demo he creates a monitoring namespace, a ClusterRole, a ServiceAccount and the binding, then applies policies: one letting host-network pods reach the local host IP, then the classic default deny that blocks all namespaced traffic except DNS lookups to CoreDNS.

## Monitoring is off by default

The last layer is visibility, split into infrastructure monitoring (host, network, storage) and application monitoring (leaks, errors, crashes). Calico components can expose Prometheus metrics, but the default configuration disables them; two configuration values and a Service per component fix that. Node exporter, installed by Helm from the private registry, covers the VMs, and the Prometheus UI confirms both feeds.

## Who should watch

Engineers new to Kubernetes networking who want to see image hygiene, private registries and default-deny policies wired together in one lab. Everything in the demo is in a public GitHub repository (frozenprocess/Tigera-Presentations), so you can rerun it at your own pace. If you already run Calico with GlobalNetworkPolicies in production, this will be familiar ground.

## Related Conf42 talks

- Mofizur Rahman's [Kubernetes Security Jumpstart](https://www.conf42.com/Cloud_Native_2021_Mofizur_Rahman_kubernetes_security_jumpstart) at Conf42 Cloud Native 2021.
- Deepu K Sasidharan on [Kubernetes security from containers to clusters](https://www.conf42.com/DevSecOps_2024_Deepu_K_Sasidharan_kubernetes_security_containers) at Conf42 DevSecOps 2024.
- Shahar Azulay on [Kubernetes observability with eBPF](https://www.conf42.com/Cloud_Native_2023_Shahar_Azulay_kubernetes_observability_ebpf) at the same event.

[Watch Reza Ramezanpour's talk](https://www.conf42.com/Cloud_Native_2023_Reza_Ramezanpour_kubernetes_security_policy_design_top10)

[Watch the talk on YouTube](https://youtu.be/86tf66ici0s).

## Watch the talk

[Container and Kubernetes security policy design: 10 critical best practices](https://www.conf42.com/Cloud_Native_2023_Reza_Ramezanpour_kubernetes_security_policy_design_top10) at Conf42 Cloud Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

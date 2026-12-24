# Six Kubernetes security tools, one UI - a guided tour with m9sweeper

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/kubenative2023/m9sweeper-kubernetes-security-four-cs

In short: Jacob Beasley (M9sweeper) at Conf42 Kube Native 2023 on securing Kubernetes cloud, cluster, container and code with open source tools

Jacob Beasley, project maintainer of the open source m9sweeper platform, ran what is really a Kubernetes security workshop at Conf42 Kube Native 2023: the four Cs of cloud native security (cloud, cluster, container, code), and for each one the CNCF-world tool that checks it, demoed through m9sweeper's UI. kube-bench, kube-hunter, kubesec, OPA Gatekeeper, Trivy and Project Falco all appear, live. The abstract calls it a lightning talk; the recording is a full workshop, so budget the time.

Beasley says he has run Kubernetes since 2016, holds the CKS and CKA, and leads the SRE team that maintains m9sweeper, so this is a vendor-of-sorts talk for an open source project, and the advice holds whether or not you install it.

## Where should you start locking down?

The API. Almost everything in Kubernetes security comes back to who can talk to the API server and what they can deploy through it. "The majority of our efforts revolve around making sure that access to that API is limited and that users can't deploy bad things with that API," Jacob Beasley said at Conf42 Kube Native 2023.

His baseline before any tooling:

- **Don't expose the API to the internet.** VPN or at least an IP allow list, so a future zero-day finds nothing to hit.
- **Don't make everybody an admin.** Map identity provider groups to namespaced roles.
- **Protect etcd** like the database it is: anyone who can edit it can bypass the API entirely.

He then walks through RBAC vocabulary (Role versus ClusterRole, RoleBinding versus ClusterRoleBinding, users living in your identity provider, service accounts for apps) with a pod-reader role bound to a user named Jane.

## Why run benchmark tools instead of a checklist?

Because Kubernetes has too many settings for a checklist to survive contact with an upgrade. kube-bench, from Aqua Security, runs the CIS Kubernetes Benchmark against your nodes; he recommends running it daily so configuration drift shows up. His demo flags check 3.2.11, kubelet server certificate rotation not enabled, on an Azure Kubernetes Service cluster where not every finding is yours to fix. kube-hunter does the attacker's view: it starts a pod and checks what an app inside the cluster can learn, and in his demo it finds an auto-injected service account token and an API that reveals the Kubernetes version, handy for picking an exploit.

## How do containers actually break out?

He explains the isolation stack: cgroups for CPU and memory, chroot for the filesystem, namespaces for processes, networking and mounts, then Kata Containers or gVisor if you want more. The easy breakout is a root container mounting the host's root filesystem through a hostPath volume. The fix is a security context with allowPrivilegeEscalation false, runAsNonRoot true and privileged false, dropping Linux capabilities you don't need (NET_ADMIN deserves a hard look), care with hostPath, and minimal service account permissions, because a service account that can create pods can create a privileged one.

kubesec scores pod manifests against these rules. Pointed at Project Falco's own pod, it scored minus 32 (minus 39 for criticals, plus 7 for passes), which is fine: Falco legitimately needs to be privileged. Everything else should not look like that.

## How do you enforce policy instead of hoping?

Pod Security Admission, the replacement for Pod Security Policies, gives three presets per namespace via the pod-security.kubernetes.io/enforce label: privileged, baseline and restricted. Start with baseline. For anything finer, OPA Gatekeeper: constraint templates hold the Rego, constraints hold the parameters. His demo requires a cost-center label on every pod outside the system namespaces (for the FinOps we are all being told to do, he notes), then lists violators, starting with the ingress controller nobody can bill. m9sweeper adds time-limited exceptions on top.

Network policies get a section too, with a fair caveat: they cannot target external hostnames, which is why people reach for Istio egress gateways or Cilium.

## What about images and runtime?

Trivy scans every image running in the cluster, can block deployments over a severity threshold, and m9sweeper wraps it with an exception request flow that emails the security team. Project Falco watches kernel calls via eBPF and Kubernetes audit logs for suspicious behaviour, such as a process opening a file for writing where it shouldn't. Falco is chatty by default; m9sweeper hashes event metadata into a signature so you can group repeats, tune noise per environment and get alerted only on new anomalies.

## Who should watch?

Platform engineers setting up a cluster's security baseline, and anyone studying for the CKS who wants every tool on the syllabus shown working. You can follow along in the free m9sweeper lab on Killercoda.

## Related Conf42 talks

- Aleksandra Drobnjak on [Kubernetes threat detection with Falcosidekick](https://www.conf42.com/Kube_Native_2024_Aleksandra_Drobnjak_kubernetes_security_falcosidekick_threat_detection) at Conf42 Kube Native 2024.
- Jose Manuel Ortega on [sharing secret keys in Docker containers and Kubernetes](https://www.conf42.com/Kube_Native_2022_Jose_Manuel_Ortega_sharing_secret_keys_docker_containers_k8s) at Conf42 Kube Native 2022.
- Jonathan Vila on [zero trust for microservices](https://www.conf42.com/Kube_Native_2023_Jonathan_Vila_secure_microservices_zerotrust_approach) at the same event.

[Watch Jacob Beasley's talk](https://www.conf42.com/Kube_Native_2023_Jacob_Beasley_m9sweeper_open_source_security_platform)

[Watch the talk on YouTube](https://youtu.be/XIboatGV9TY).

## Watch the talk

[M9sweeper, the Open Source Kubernetes Security Platform](https://www.conf42.com/Kube_Native_2023_Jacob_Beasley_m9sweeper_open_source_security_platform) at Conf42 Kube Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

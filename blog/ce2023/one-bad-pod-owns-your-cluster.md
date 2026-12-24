# One bad pod owns your cluster, and PSP's replacements won't save you

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/ce2023/one-bad-pod-owns-your-cluster

In short: Chris Nesbitt-Smith (UK Government) at Conf42 Chaos Engineering 2023 on the death of PodSecurityPolicy and why cluster-enforced policy is not real security

A vanilla Debian container with one hostPath volume is enough to take over a Kubernetes cluster, no tooling required. Chris Nesbitt-Smith, a consultant with the UK Government and a Kubernetes user since 0.4, shows it live at Conf42 Chaos Engineering 2023, then walks through what replaces the deprecated PodSecurityPolicy - and finishes by arguing that none of the replacements gives you real security on their own.

He warns early that he has opinions, and he is not lying. It is a fast, funny, recorded-in-a-room talk that takes you on what he calls a roller coaster: problem, solution, problem, tool, problem.

## What can one bad pod actually do?

PodSecurityPolicy let cluster admins limit what pods could do: run as root, open host ports, mount certain volume types. Nesbitt-Smith shows what happens when those limits are missing. On a fresh kind cluster, he starts a plain Debian pod that mounts the host's root filesystem, then puts the host's binaries on his path, symlinks in the kubelet's config and uses the kubelet's own certificates to talk to the API server.

From there he can list every pod and node. The API server rightly refuses a kubectl exec from a kubelet, but that barely matters: impersonating a node, he can relabel it, pull workloads onto the node he owns, talk to the container runtime socket, cordon and drain every other node and copy their taints and tolerations onto his own. A pod on the host network is a quieter path to the same end: grab port 443 or 80 once the real ingress pod is gone and sit between your users and your apps. "You can be kind of one bad pod away from losing absolutely everything that you own," he said at Conf42 Chaos Engineering 2023.

## Why did PodSecurityPolicy die?

PSPs existed since Kubernetes 1.0 and never left beta. They were deprecated in 1.21 and removed in 1.25. The idea was sound; the usability was not:

- The policy is tied to the user who created the pod, not the workload. Nobody creates pods - deployments, stateful sets and jobs do, so the identity in play is a controller's service account.
- Some fields do not just accept or reject; they mutate the pod, which the docs do not make clear.
- With several overlapping policies, evaluation order is confusing and in some ways unpredictable.
- It only applies to new pods, so a policy change can break a running workload silently until the next reschedule, when a node fails at the worst possible moment.

## What replaces it?

The built-in answer is Pod Security Standards with Pod Security Admission: three fixed levels. Privileged is anything goes, baseline stops the obvious attacks and most workloads should run there unchanged, and restricted is the one to aspire to. Fixed, universal levels are easy to communicate and test. The catch: they apply per namespace, via a label, with no fine-grained exemptions. One workload that cannot meet restricted drags its whole namespace down a level. His verdict on who benefits is dry: mainly vendors shipping software onto Kubernetes, who can prove it runs under restricted.

For everything else there is a long list of admission tools - Kyverno, Kubewarden, OPA Gatekeeper, jsPolicy, Polaris and more - or your own webhook, which is just something that answers 200 or not 200. There is no like-for-like mapping from PSP, and he recommends refactoring tangled old policies rather than porting them. Still, he built a converter that takes an existing PSP and emits Kyverno, Kubewarden or Gatekeeper policies, and demos it in the browser, bugs and all; some mappings fail because of limits in the engines themselves.

## So should you migrate at all?

Here is the twist. "Using a cluster enforced policy does not guarantee any real security," he says, and the cure may be worse than the disease. The vulnerabilities trending in the wild - PwnKit, Dirty Pipe, Dirty COW - are attacks admission policy would not stop. The answers, he says, "are simple, but not necessarily easy", and he runs out of time before giving them, leaving a list instead: seccomp, AppArmor, SELinux, kernel-level protection, eBPF, version-controlled policy as code, GitOps, testing, secure by design, zero trust, and the cultural change that has to go with it.

## Who should watch

Platform engineers who still have PSP-shaped holes in their mental model of Kubernetes security, and anyone who thinks an admission controller is the end of the story. The demo alone is worth showing to whoever keeps asking for cluster-admin. The ending is a tease, so budget time for the follow-up reading.

## Related Conf42 talks

- Ara Pulido on [policy as code with OPA Gatekeeper](https://www.conf42.com/Cloud_Native_2021_Ara_Pulido_poilcyascode_kubernetes_opa_gatekeeper) at Conf42 Cloud Native 2021.
- Reza Ramezanpour on [Kubernetes security policy design](https://www.conf42.com/Cloud_Native_2023_Reza_Ramezanpour_kubernetes_security_policy_design_top10) at Conf42 Cloud Native 2023.
- Noaa Barki on [Kubernetes policy with OPA, Conftest and Gatekeeper](https://www.conf42.com/Cloud_Native_2022_Noaa_Barki_open_policy_agent_conftest_gatekeeper_kubernetes_policy_in_action) at Conf42 Cloud Native 2022.

[Watch Chris Nesbitt-Smith's talk](https://www.conf42.com/Chaos_Engineering_2023_Chris_NesbittSmith_pod_security_policy)

[Watch the talk on YouTube](https://youtu.be/bpj5bRAJ2J0).

## Watch the talk

[Pod Security Policy is Dead, Long Live...?](https://www.conf42.com/Chaos_Engineering_2023_Chris_NesbittSmith_pod_security_policy) at Conf42 Chaos Engineering 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

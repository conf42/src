# Kubernetes security is more locks on the bike, never a safe bike

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/cloud2021/kubernetes-security-is-a-spectrum

In short: Mofizur Rahman (IBM) at Conf42 Cloud Native 2021 on a Kubernetes security starter map, from base images and RBAC to admission webhooks and scanners

The strongest padlock you can buy off the shelf took a YouTube lock-picker about four minutes. At Conf42 Cloud Native 2021, [Mofizur Rahman](https://www.conf42.com/Cloud_Native_2021_Mofizur_Rahman_kubernetes_security_jumpstart), Developer Advocate at IBM, used that to set up his main point: security is a spectrum, and the job is to make your Kubernetes cluster more secure layer by layer, with the right tool at each layer, until breaking in isn't worth anyone's time.

He is clear that this is a jumpstart, not an in-depth tutorial: a checklist of what to worry about and which tools exist, with a few short demos.

## Why is security a spectrum?

His opening is a slideshow of real-world security theatre: a door with the code written on it, a turnstile next to a wide gap, a camera blocked by a sign. Then the padlock that was declared the strongest in the world, beaten by a lock-picker in about four minutes. "Things can be more secure or less secure. Never just secure," Mofizur Rahman said at Conf42 Cloud Native 2021. Software is worse off than doors because, once it touches the internet, everything on the internet is an adversary.

## What should you lock down first?

He walks the stack in order:

- **Application**: follow the best practices of your language and runtime. Common sense, he notes, is not that common.
- **Container**: no unknown base images, and never latest. A specific tag is good; a digest SHA is best, because it pins exactly what you tested. Rebuild to pick up vulnerability fixes. Prefer Alpine over Debian, and scratch images for compiled languages such as Go, C, C++, Rust, or Java with GraalVM.
- **Image**: least privilege. Run as an unprivileged user, never root. "Root is the root of all evil," as he puts it: a root container that escapes is root on the host.
- **Infrastructure**: don't expose nodes. He cites the Tesla cryptojacking case, where an unauthenticated Kubernetes dashboard leaked AWS credentials. Treat metadata such as node IPs as valuable, harden nodes (no SSH), and keep both OS and Kubernetes versions current.
- **Network**: by default any pod can talk to any pod. Use network policies, for example back end accepts traffic only from front end.

## What about the cluster at runtime?

- **RBAC**: can subject verb object, scoped to the cluster or a namespace. His example lets user Jane get, watch and list pods in default, so kubectl get pods works and delete pod fails.
- **Resource quotas and limits**: a compromised pod can't starve the cluster, the scheduler packs better (he cites 70 to 80% utilisation), and equal requests and limits give the Guaranteed QoS class, so the pod is evicted last.
- **Central logging and monitoring**, outside the cluster, because pods are ephemeral and so are their logs.
- **Admission webhooks**: mutate requests to add a default quota, or reject anything without one, or with privilege escalation, or without an SELinux profile.
- **Encrypt etcd at rest**. Kubernetes secrets are only base64-encoded, so use a KMS from your cloud or HashiCorp Vault and inject secrets at runtime.

## Which tools did he show?

He stresses none of it is an endorsement. For image scanning: Anchore, Clair, Dockle, Snyk and Trivy. The demos run Dockle on a deliberately bad test image (credentials in environment variables, uncleared apt caches) and Trivy on golang:latest, a long list of CVEs; both can fail a CI build. For runtime: Falco from Sysdig, SELinux and seccomp. For networking, your overlay's own policies (IBM Cloud uses Calico). For image provenance: Grafeas, in-toto and Portieris, which has an admission webhook that only admits images from allowed sources.

For auditing, kube-bench from Aqua Security checks a running cluster, while kubeaudit and kubesec check YAML before deploy. kubeaudit flags the demo deployment for no AppArmor, the default service account, a missing security context, no run-as-non-root and unset privilege escalation; kubesec gives it a score of 4 and suggests the same fixes. OPA gets a mention as the most flexible option, too big to demo here. Service meshes (Istio, Linkerd, Kuma) add mTLS between services and traffic visibility.

## Who should watch

Developers and new platform engineers who need the whole map before going deep. Security specialists will know the list; the value is in its order and the CI-ready tools.

## Related Conf42 talks

- Brian Vermeer on [securing containers by breaking in](https://www.conf42.com/Cloud_Native_2021_Brian_Vermeer_containers_breaking_in) at the same event.
- Ara Pulido on [policy-as-code with OPA and Gatekeeper](https://www.conf42.com/Cloud_Native_2021_Ara_Pulido_poilcyascode_kubernetes_opa_gatekeeper).
- Reza Ramezanpour on [Kubernetes security policy design](https://www.conf42.com/Cloud_Native_2023_Reza_Ramezanpour_kubernetes_security_policy_design_top10) at Conf42 Cloud Native 2023.

[Watch the talk on YouTube](https://youtu.be/FGfsf2pyF5Y).

## Watch the talk

[Kubernetes Security Jumpstart](https://www.conf42.com/Cloud_Native_2021_Mofizur_Rahman_kubernetes_security_jumpstart) at Conf42 Cloud Native 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

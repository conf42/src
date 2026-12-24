# Every one of 10,000 scanned Kubernetes clusters was misconfigured

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/cloud2023/kubescape-10k-clusters-misconfiguration-stats

In short: Rotem Refael (ARMO) at Conf42 Cloud Native 2023 on what Kubescape found scanning 10,000+ Kubernetes clusters, and why DevOps now owns the fix

If your cluster passed every security check, you'd be the first. At Conf42 Cloud Native 2023, [Rotem Refael](https://www.conf42.com/Cloud_Native_2023_Rotem_Refael_scanning_10k_kubernetes_clusters), Director of Engineering at ARMO, shared what the open-source scanner Kubescape found across more than 10,000 Kubernetes clusters: 100% had at least one misconfiguration, 65% had at least one high-severity one, and half failed 14 or more controls.

It's a short talk built around a data set. ARMO makes Kubescape, so the tool gets its pitch, but the numbers are the reason to watch.

## Who owns Kubernetes security now?

Not the CISO, Refael argues. Survey data on her slides puts DevOps (and its DevSecOps and other Ops cousins) as the role most responsible for container and Kubernetes security, and Kubescape's own users match: a bit over 60% of the people scanning were DevOps. "DevOps are the new security personas," Refael said at Conf42 Cloud Native 2023.

The other half of her framing is a quote from Gartner on the slides: through 2025, more than 99% of cloud breaches will have a root cause in customer misconfigurations or mistakes. So the job splits in two. Posture management finds known vulnerabilities and misconfigurations early, ideally in CI/CD. Runtime protection catches what you couldn't know ahead of time, through behavioural analysis and network segmentation.

## Where the data comes from

Kubescape, a CNCF sandbox project installed with a Helm chart, scans clusters (plus Git repositories and container registries) against frameworks including NSA, MITRE and ARMO's own best practices, and reports to the ARMO platform. The data set skews small: most users ran a single cluster, 33% ran two to four, and about a third of clusters had fewer than five nodes. Roughly half the users were in North America and a third in Europe.

Scores are risk scores, so lower is better. Keep yours below 30; above 60 puts you in the worst 5%, below 10 in the best 10%.

## The misconfigurations that keep showing up

The top five: privileged containers, cluster-admin bindings, missing resource policies, containers without an immutable file system, and ingress and egress not blocked. Then the percentages:

- 63% of clusters exposed workloads outside the cluster without proper ingress blocking.
- 63% had workloads without proper resource limits, which she flags as a security problem as well as a noisy-neighbour one.
- 37% had applications with credentials in configuration files. Kubescape greps for passwords, JWTs and private keys, and keeps finding them.
- 35% ran workloads with insecure capabilities, and 23% ran applications with dangerous Linux capabilities.

"So, running privilege container is a big no no," Refael said. Her slides spell out why: a privileged container cancels the container isolation concept and leaves you exposed to kernel vulnerabilities. The fix is boring and well known: run as a non-root user and group, and set allowPrivilegeEscalation to false.

## And the images?

Worse. 63% of containers had one or more vulnerabilities, 46% had at least one critical, and 53% had at least one remote code execution vulnerability. The usual suspects at the top of the list were glibc and libpcre. Her rule is simple: a critical CVE is mandatory to fix, especially an RCE.

Her closing point is about volume. Teams are drowning in findings, which is why ARMO was working on vulnerability relevancy, flagging only what actually loads into memory at runtime. She saved that for a follow-up talk.

## Who should watch

Platform and DevOps engineers who inherited cluster security without asking for it, and anyone who needs numbers to justify an afternoon of fixing securityContext blocks. If you already run Kubescape or a similar scanner in CI, the stats are the value, not the method.

## Related Conf42 talks

- Yiscah Levy-Silas, also of ARMO, on [open source security in public repos and registries](https://www.conf42.com/Cloud_Native_2023_Yiscah_LevySilas_unpacking_open_source_security) at the same event.
- Ben Rockwood on [cloud native posture management](https://www.conf42.com/Cloud_Native_2023_Ben_Rockwood_posture_management) at Conf42 Cloud Native 2023.
- Reza Ramezanpour on [Kubernetes security policy design](https://www.conf42.com/Cloud_Native_2023_Reza_Ramezanpour_kubernetes_security_policy_design_top10) at Conf42 Cloud Native 2023.

[Watch the talk on YouTube](https://youtu.be/qkyoMCV9PwU).

## Watch the talk

[What We've Learned from Scanning 10K+ Kubernetes Clusters](https://www.conf42.com/Cloud_Native_2023_Rotem_Refael_scanning_10k_kubernetes_clusters) at Conf42 Cloud Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

# Kubernetes security, one layer at a time from etcd to ingress

Conf42 Blog, 2026-12-10. https://www.conf42.com/blog/im2024/kubernetes-security-four-layers

In short: Manpreet Singh Sachdeva (Walmart Global Tech) at Conf42 Incident Management 2024 on securing Kubernetes control plane, nodes, workloads and network

A Kubernetes cluster with a weakly authenticated API server is a cluster someone else can run. Manpreet Singh Sachdeva, Staff Software Engineer at Walmart Global Tech, opened his Conf42 Incident Management 2024 talk from that premise and walked through a layered checklist: control plane, nodes, workloads and network, each with the specific controls and open source tools that close its gaps.

It is a structured best-practices tour rather than a deep technical session, and it comes with a useful list of open source resources at the end.

## Why does Kubernetes need a layered approach?

Kubernetes lets teams scale applications in and out on demand, which also makes clusters prime targets. A single flaw can mean a data breach, an outage and reputational damage; he cites Log4j as the reminder of how far one vulnerability travels. His framing uses the four Cs (cluster, container, cloud and code) and then splits the cluster into four layers to defend.

## Lock the control plane first

The control plane is the cluster's brain. Three controls:

- **API server authentication and authorisation.** OAuth or OpenID Connect for strong authentication, and RBAC for fine-grained permissions. His example: a developer can create and delete freely in staging, but in production the same role cannot edit or delete anything, while DevOps, SRE and incident managers each get their own roles.
- **etcd encryption at rest.** etcd holds the cluster state, so leaving it unencrypted exposes everything, even in a proof of concept.
- **Network policies** to control pod-to-pod traffic and limit lateral movement, enforced with tools such as Calico or Cilium.

## Then the nodes and the workloads

Anyone with node-level access can remove workloads and read secrets. Harden the OS with a minimal distribution such as Ubuntu Minimal and follow the CIS benchmarks. Confine containers with AppArmor or SELinux profiles so they can only do what they are meant to. Secure the kubelet by enforcing TLS and restricting access to its API, so only authorised clients holding the right certificates can talk to it.

For workloads, the first rule is no unnecessary root or elevated privileges. Pod Security Policies are deprecated; Pod Security Admission now enforces the baseline, restricted or privileged profiles of the Pod Security Standards. Runtime security means watching containers for malicious behaviour with a tool like Falco, which alerts on rule matches. Secrets never go in code or plain-text ConfigMaps that anyone with list access can copy; use a manager such as HashiCorp Vault, AWS Secrets Manager or Azure's equivalent, with rotation on a 30- or 90-day policy.

## And the network around it all

A service mesh such as Istio or Linkerd gives mutual TLS between microservices. External services go through an ingress controller such as NGINX Ingress Controller with TLS, and Kubernetes NetworkPolicies define both ingress and egress rules. Clusters exposed to the internet need DDoS protection from the cloud provider, such as AWS Shield or Azure DDoS Protection.

## What does the failure look like?

His real-world example is a 2021 incident in which an attacker reached a cluster's API server through weak authentication, extracted secrets and other sensitive data, and tampered with running workloads, causing a service disruption. His prevention list matches the talk: strong API authentication with RBAC, etcd encryption and secured communication, and regular, ideally automated, security audits to catch misconfigurations such as a missing RBAC rule.

The best-practices summary is short: audit against the CIS benchmarks continuously, monitor in real time with Falco or Sysdig and route the alerts to your paging channels, apply least privilege everywhere, and automate patching of the API server, etcd and kubelet through CI/CD so known vulnerabilities do not linger.

"As Kubernetes continues to drive cloud native innovation, security cannot be an afterthought," Manpreet Singh Sachdeva said at Conf42 Incident Management 2024. He points anyone wanting depth to the Certified Kubernetes Security Specialist (CKS) exam, which requires the CKA first.

## Where to read more

His resource list, all open source: the Kubernetes docs on encrypting data at rest, the seccomp and AppArmor tutorials and the security checklist, Aqua Security's Trivy scanner, Sysdig Secure's threat docs, the AppArmor wiki, Falco's documentation, and the OWASP Kubernetes Security Cheat Sheet.

## Who should watch

Platform and DevOps engineers who own clusters and want a checklist to audit against, and incident responders who need to know which control failed when a cluster is breached. Seasoned Kubernetes security people will know all of it; the resource list is still handy to pass on.

## Related Conf42 talks

- Reza Ramezanpour on [Kubernetes security policy design](https://www.conf42.com/Cloud_Native_2023_Reza_Ramezanpour_kubernetes_security_policy_design_top10) at Conf42 Cloud Native 2023.
- Deepu K Sasidharan on [Kubernetes and container security](https://www.conf42.com/DevSecOps_2024_Deepu_K_Sasidharan_kubernetes_security_containers) at Conf42 DevSecOps 2024.
- Michael Levan on [Kubernetes secret management with Vault](https://www.conf42.com/Cloud_Native_2023_Michael_Levan_kubernetes_secret_management_vault) at Conf42 Cloud Native 2023.

[Watch Manpreet Singh Sachdeva's talk](https://www.conf42.com/Incident_Management_2024_Manpreet_Singh_Sachdeva_26_kubernetes_security_practices)

[Watch the talk on YouTube](https://youtu.be/OUDfmsQCQFE).

## Watch the talk

[Securing Kubernetes: Best Practices and Strategies for the Modern Era](https://www.conf42.com/Incident_Management_2024_Manpreet_Singh_Sachdeva_26_kubernetes_security_practices) at Conf42 Incident Management 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

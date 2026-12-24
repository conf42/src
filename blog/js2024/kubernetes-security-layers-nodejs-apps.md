# Your Node.js pod is only as safe as the kubelet nobody patched

Conf42 Blog, 2026-12-09. https://www.conf42.com/blog/js2024/kubernetes-security-layers-nodejs-apps

In short: Manpreet Singh Sachdeva (Walmart Global Tech) at Conf42 JavaScript 2024 on securing Kubernetes for JavaScript apps, layer by layer from control plane to network

Containerising a Node.js app is the easy part; the cluster around it has four separate doors to lock. At Conf42 JavaScript 2024, Manpreet Singh Sachdeva, Staff Software Engineer at Walmart Global Tech, laid out a layered security checklist for JavaScript workloads on Kubernetes: the control plane, the nodes, the workloads themselves and the network, finishing with a Dockerfile and a NetworkPolicy for a Node.js app.

This is a broad overview for application developers who deploy to Kubernetes rather than a deep technical session for platform security engineers. Its value is the map: one tool or practice per layer, in the order an attacker would meet them.

## Why should a JavaScript developer care about cluster security?

Because the cluster is where your app's secrets live. He frames it with the four Cs (cluster, container, cloud and code) and a reminder of what a compromised cluster costs: deleted production pods, leaked customer credentials and the reputational bill that follows. He cites a 2021 incident in which an attacker reached a cluster with admin access and deleted payment-critical apps, without naming the company.

## What does each layer need?

**Control plane.** Strong authentication on the API server (OAuth or OpenID) and RBAC tied to groups, so developers get read-only access, the on-call or DevOps group gets production admin, and testers may not see production at all. Encrypt etcd at rest, since it holds secrets, keys and certificates, and limit who can read it. Kubernetes networking is open by default, so add network policies with Calico or Cilium.

**Nodes.** A minimal hardened OS patched against the CIS benchmarks, and kernels kept current as Kubernetes versions move. AppArmor or SELinux profiles to restrict what containers can do on the host. And TLS on the kubelet, the one he sees forgotten: "I've seen some teams, they will secure the API server, they will secure the workloads, but the kubelet security sometimes is discarded and, ignored," Manpreet Singh Sachdeva said at Conf42 JavaScript 2024.

**Workloads.** Pod Security Policies are deprecated; Pod Security Admission enforces the privileged, baseline and restricted profiles instead. Least privilege means nobody execs into a container as root. Falco or Aqua Security watch for suspicious behaviour at runtime, with Falco rules feeding alerts. Secrets go in HashiCorp Vault or the cloud provider's secrets manager, never in plain text in a manifest.

**Network.** A service mesh such as Istio or Linkerd for mutual TLS between services, an NGINX ingress controller and NetworkPolicies for what enters and leaves the cluster, and AWS Shield or Google Cloud Armor in front of anything public for DDoS protection.

## What does that look like for a Node.js app?

Two small examples. A Dockerfile that creates `appuser` with `useradd` and switches to it with `USER`, so the process never runs as root. And a NetworkPolicy named `allow-nodejs` that selects pods labelled `app: nodejs-app` and only accepts ingress from pods with matching labels. Two caveats a careful viewer will spot: the example builds on `node:14`, which reached end of life in 2023, and his remark that secrets should "at least" be base64-encoded describes Kubernetes' default encoding, which is not encryption, which is why the Vault advice matters.

He rounds off with the process side: regular configuration audits, MFA for access to the Kubernetes API, Prometheus, Grafana and Kibana for alerting, and security patches applied promptly. His reading list includes Kubernetes Up and Running and Node.js Design Patterns.

## Who should watch?

JavaScript and full-stack developers whose apps run on Kubernetes and who want to know which layers exist and who owns them. Platform engineers will recognise all of it and might use it as a talk to send to their app teams.

## Related Conf42 talks

- Manpreet Singh Sachdeva on [Kubernetes security practices](https://www.conf42.com/Incident_Management_2024_Manpreet_Singh_Sachdeva_26_kubernetes_security_practices) at Conf42 Incident Management 2024.
- Aleksandra Drobnjak on [threat detection with Falco and Falcosidekick](https://www.conf42.com/Kube_Native_2024_Aleksandra_Drobnjak_kubernetes_security_falcosidekick_threat_detection) at Conf42 Kube Native 2024.
- Chris Nesbitt-Smith on [pod security policy](https://www.conf42.com/Chaos_Engineering_2023_Chris_NesbittSmith_pod_security_policy) at Conf42 Chaos Engineering 2023.

[Watch Manpreet Singh Sachdeva's talk](https://www.conf42.com/JavaScript_2024_Manpreet_Singh_Sachdeva_37_kubernetes_bestpractices_security)

[Watch the talk on YouTube](https://youtu.be/2rI1zo0vtrc).

## Watch the talk

[Kubernetes security for JavaScript applications](https://www.conf42.com/JavaScript_2024_Manpreet_Singh_Sachdeva_37_kubernetes_bestpractices_security) at Conf42 JavaScript 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

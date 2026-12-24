# Kubernetes secrets are just base64 - and the rest of the hardening list

Conf42 Blog, 2026-12-08. https://www.conf42.com/blog/devsecops2024/kubernetes-secrets-are-just-base64

In short: Deepu K Sasidharan (Okta) at Conf42 DevSecOps 2024 on Kubernetes hardening - RBAC with OIDC, real secret management, network policies, non-root containers

A stock Kubernetes Secret is a plain-text resource holding base64 strings, and base64 is not encryption. Deepu K Sasidharan, Senior Developer Advocate at Okta, co-lead of JHipster and author of the KDash dashboard, made that the centrepiece of his Conf42 DevSecOps 2024 talk: a tour of Kubernetes security best practices for the cluster, the infrastructure underneath it and the containers on top, most of which are not enabled by default.

It is a practical checklist talk with commands and manifests, the kind you finish with a list of tickets.

## What does Kubernetes give you out of the box?

Four layers: TLS for all API communication, a pluggable authentication layer, authorisation through one or more models, and admission control modules that validate every authorised request except reads. The point he makes up front is that the defaults stop there. "Most of the security best practices, are not enabled by default," Deepu K Sasidharan said at Conf42 DevSecOps 2024.

## RBAC plus OIDC is the access story

Of the authorisation models (ABAC, RBAC, Node, Webhook), RBAC is the one he recommends: the most widely used, flexible enough to mirror your organisation's access rules. Check it with `kubectl cluster-info dump | grep authorization-mode`, and enable it with `--authorization-mode=RBAC,Node` on the API server. Then Roles, ClusterRoles and their bindings, scoped to namespaces or resources.

For authentication, OpenID Connect beats client certificates, basic auth and static tokens. Nothing sensitive sits on the user's laptop, onboarding and offboarding happen in the identity provider, and you inherit MFA, passkeys and hardware keys like YubiKeys. The flow: `kubectl` calls kubelogin, which opens a browser to the OIDC provider (Okta or Auth0 in his example), swaps the response for an access token, and hands it back to `kubectl` for API calls. Bind RBAC to groups from the provider and user management leaves the cluster entirely.

## So what do you use instead of Secrets?

Three options, in increasing order of security and setup effort:

- **Sealed Secrets.** A controller in the cluster holds a key pair; developers encrypt with the public key using the `kubeseal` CLI and commit the result to Git. The controller decrypts it into a normal Secret. Simple, GitOps-friendly, best for small teams.
- **External Secrets Operator.** A SecretStore describes how to reach HashiCorp Vault, AWS or Google Secrets Manager or Azure; an ExternalSecret manifest names what to fetch and contains nothing sensitive, so it can be committed. The operator syncs values into Kubernetes Secrets. Better for bigger teams.
- **Secrets Store CSI driver.** A SecretProviderClass is referenced in the pod's volume spec, and the secret is mounted into a tmpfs volume for that pod only, removed when the pod goes. No Kubernetes Secret is created, so even someone allowed to read Secrets sees nothing. Most secure, most tedious.

With the first two you still need RBAC on the resulting Secrets, since they are base64 again once inside the cluster.

## The rest of the list

For the cluster: keep Kubernetes and `kubectl` current (check the Kubernetes security and disclosure page; kOps and kubeadm help on-prem), lock down kubelet HTTP endpoints, API and SSH for non-admins, use network policies so a compromised pod can't chain into its neighbours, keep workloads out of the default namespace, and set resource quotas, limit ranges and container limits so one rogue library can't take down the node. Audit logging plus Prometheus and Grafana alerts on ingress, egress and unknown IPs round it out.

For infrastructure: TLS everywhere, etcd behind TLS, a firewall, encryption and strong credentials, IAM policies on EKS, GKE or AKS, frequent credential rotation, and restricted access to the cloud metadata API.

For containers: never run as root (use a least-privileged user and `--chown` on Docker copies), use minimal official images with deterministic tags (`node:14.2.0-alpine3.11`, not `node:14-alpine`), block unneeded kernel modules, scan images in CI with Clair, Anchore or Snyk and fail the build on findings, audit with Docker Bench for Security, and use Pod Security Admission to limit host access. His reason for the last one: more than a million Docker images have been found carrying malware at different times.

## Who should watch

Anyone running a production cluster who hasn't audited it against a list like this, and teams still committing base64 Secrets to a private repo and hoping. Platform engineers who've done all of it can skim to the secrets comparison.

## Related Conf42 talks

- Thiyagarajan Aramudhan (GM Financial) on [a five-level Kubernetes security framework](https://www.conf42.com/DevSecOps_2024_Thiyagarajan_Aramudhan_kubernetes_framework_security), also at Conf42 DevSecOps 2024.
- Graziano Casto (Mia-Platform) on [policy as code for RBAC authorisation](https://www.conf42.com/DevSecOps_2024_Graziano_Casto_policy_rbac_authorization), also at Conf42 DevSecOps 2024.
- Mofizur Rahman (IBM) on [a Kubernetes security jumpstart](https://www.conf42.com/Cloud_Native_2021_Mofizur_Rahman_kubernetes_security_jumpstart) at Conf42 Cloud Native 2021.

[Watch Deepu K Sasidharan's talk](https://www.conf42.com/DevSecOps_2024_Deepu_K_Sasidharan_kubernetes_security_containers)

[Watch the talk on YouTube](https://youtu.be/y0jrcNUw2nQ).

## Watch the talk

[Mastering Kubernetes Security: From Containers to Cluster Fortresses](https://www.conf42.com/DevSecOps_2024_Deepu_K_Sasidharan_kubernetes_security_containers) at Conf42 DevSecOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

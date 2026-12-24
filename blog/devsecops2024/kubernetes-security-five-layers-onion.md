# Kubernetes security as five layers, from firewall to code review

Conf42 Blog, 2026-12-08. https://www.conf42.com/blog/devsecops2024/kubernetes-security-five-layers-onion

In short: Thiyagarajan Aramudhan (GM Financial) at Conf42 DevSecOps 2024 on securing Kubernetes in five layers - infrastructure, cluster, container, application, code

A Kubernetes cluster with no RBAC, no pod security and no network policy lets any pod talk to anything, which is also the default. Thiyagarajan Aramudhan, Cloud Services Manager at GM Financial, spent his Conf42 DevSecOps 2024 talk taking one such architecture and hardening it layer by layer: infrastructure, cluster, container, application and code, with a tool for each on Azure, AWS and open source.

It is an overview talk rather than an internals one: a map of which control belongs where, and a reasonable checklist to hold your own cluster against.

## Why bother with a framework at all?

He opens with Red Hat's Kubernetes security report: 67% of organisations delayed deployments because of Kubernetes security concerns, and 46% lost revenue to a Kubernetes security incident. "Wait, no need to be panic. Let's stay alert," he said at Conf42 DevSecOps 2024, which is the right tone for a slide of scary percentages.

The starting point is a typical API and web app: a UI going through API management to two services on Kubernetes, talking to a database, a service bus, a key vault and external services. Requests reach API management with no controls in front, and pods have no restrictions on who they talk to. He calls it what it is: very high risk.

## Level by level, what goes where?

The approach is the onion: each layer assumes the one outside it can fail.

| Level | What he adds | Example tools |
|---|---|---|
| 1. Infrastructure | Firewall in front of API management, subnets, NSGs, patching | Azure Security Center, NSGs, Azure Firewall; AWS Security Hub, security groups, WAF; OS hardening |
| 2. Cluster | RBAC, network policy, encrypted pod traffic | Azure RBAC and Policy, AWS IAM roles, Calico, Istio |
| 3. Container | Minimal base images, image scanning, signed images, runtime monitoring | Azure Container Registry, Amazon ECR and Inspector, Trivy, Clair, security contexts |
| 4. Application | Secure coding, secrets out of the code | Azure Key Vault, AWS Secrets Manager, HashiCorp Vault, Sealed Secrets |
| 5. Code | Code reviews, static and dynamic analysis, automated compliance checks | Azure DevOps and AWS CodePipeline security features, SonarQube, Open Policy Agent |

He scores each layer as 20% of the way to a secured system, so finishing level five gets you to 100%. Read that as a progress bar for the talk rather than a measurement; nobody's cluster is ever 100% secure.

## Default deny first, then open what you need

The most actionable step sits at level two. Set a Calico global policy of default deny for all incoming traffic, then add network policies that allow each pod to reach only its corresponding services. Istio (available as an add-on on AKS) handles encrypting the pod-to-pod communication through its sidecar. That one pattern turns any-pod-can-call-the-key-vault into an explicit allow list.

At the container level the advice is the boring kind that works: small base images, scan them in the registry, sign them, and watch them at runtime. At the application level, secrets live in Key Vault, Secrets Manager or Vault, not in the repo.

## What comes after level five?

Two extras: AIOps for proactive threat detection and automated remediation, and zero trust, "never trust, but always verify", applied as granular access control. Observability tools such as Grafana sit across all five layers to catch vulnerability alerts in real time.

His closing line is the one to keep: "securing Kubernetes is not a one size fits all solution." You pick the tools by cloud provider or go open source; the point is that every layer has an owner.

## Who should watch

Teams putting their first services on AKS or EKS, and managers who need a one-page picture of where Kubernetes security controls live and which product covers each. If you already run default-deny network policies and signed images, you will find it a familiar checklist.

## Related Conf42 talks

- Deepu K Sasidharan (Okta) on [Kubernetes security from containers to cluster](https://www.conf42.com/DevSecOps_2024_Deepu_K_Sasidharan_kubernetes_security_containers), also at Conf42 DevSecOps 2024.
- Reza Ramezanpour on [designing Kubernetes security policies](https://www.conf42.com/Cloud_Native_2023_Reza_Ramezanpour_kubernetes_security_policy_design_top10) at Conf42 Cloud Native 2023.
- Gufran Mirza on [securing Kubernetes with the Istio service mesh](https://www.conf42.com/DevSecOps_2023_Gufran_Mirza_securing_kubernetes_istio_service_mesh) at Conf42 DevSecOps 2023.

[Watch Thiyagarajan Aramudhan's talk](https://www.conf42.com/DevSecOps_2024_Thiyagarajan_Aramudhan_kubernetes_framework_security)

[Watch the talk on YouTube](https://youtu.be/WnKxcB9D7Hw).

## Watch the talk

[Securing the Kubernetes Ecosystem: A Comprehensive Multi-Level Framework](https://www.conf42.com/DevSecOps_2024_Thiyagarajan_Aramudhan_kubernetes_framework_security) at Conf42 DevSecOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

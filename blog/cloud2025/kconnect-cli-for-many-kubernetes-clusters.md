# kconnect turns kubeconfig juggling into one login command

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/cloud2025/kconnect-cli-for-many-kubernetes-clusters

In short: Sai Sandeep Ogety of PeopleCert at Conf42 Cloud Native 2025 demos kconnect, an open-source CLI for discovering and logging into EKS, AKS and Rancher clusters.

Somewhere, an SRE is pasting a kubeconfig into the wrong file during an incident. Sai Sandeep Ogety, DevOps Institute Ambassador with PeopleCert, presented kconnect at Conf42 Cloud Native 2025: an open-source CLI that discovers Kubernetes clusters across EKS, AKS and Rancher, authenticates you with your existing identity provider, and writes the kubeconfig for you.

It is a tool walkthrough with a live demo, short and practical. Sai is a user and advocate of the project, which he says is owned by Fidelity, with docs at fidelity.github.io/kconnect.

## A thousand clusters, one CLI

The motivation is scale. Sai describes an environment of roughly a thousand clusters, across on-prem and cloud. For every SRE, platform and DevOps engineer, reaching a cluster meant finding the right config, switching context, and dealing with each provider's own authentication. Multiply by a thousand and it eats real time.

kconnect replaces that with one flow: authenticate, discover the clusters your credentials can see, pick one, and get a generated kubeconfig. The supported platforms are AWS EKS, Azure AKS and Rancher.

## Authentication you already have

The part security teams will care about is that kconnect plugs into existing identity rather than inventing its own. It supports SAML (building on the saml2aws project), Azure Active Directory through the Microsoft Authentication Library for Go, AWS IAM credentials or roles, and Rancher token-based auth. An organisation can also ship company-wide configuration defaults so everyone authenticates the same way.

Sai's team uses it beyond humans at a terminal: it handles role-based cluster authentication for platforms like Jenkins and SonarQube, and runs behind their application deployment tooling to switch contexts across clusters.

## Aliases and history are the quality-of-life win

Every connection is saved to a history. Give a cluster an alias when you connect, and next time you reconnect by alias without repeating discovery. Nobody should have to remember a full EKS cluster ARN at 3 a.m.

The demo shows the full loop: apply a config file, connect to EKS using SAML with Google Apps as the identity provider (the prompt also offers Azure AD, ADFS and Ping, among others), choose an account, set the alias "dev", and run kubectl against pods that had been up for 27 hours. Then a reconnect by alias, a password prompt, and done.

It runs on Linux, macOS and Windows, installs via a package manager or from GitHub, and has the usual open-source contribution path: fork, change, PR, review.

## Who should watch

SREs and platform engineers with more clusters than they can name, especially in mixed EKS, AKS and Rancher shops with SAML or Azure AD in front. Teams with one or two clusters and a working kubectx habit can skip it.

## Related Conf42 talks

- [Yuriy Bezsonov on scaling multi-cluster Kubernetes with GitOps](https://www.conf42.com/Kube_Native_2024_Yuriy_Bezsonov_multicluster_kubernetes_gitops) covers managing the fleet, not just logging into it.
- [Stephen Levine on scaling multi-cluster Kubernetes at Teleport Cloud](https://www.conf42.com/Kube_Native_2023_Stephen_Levine_scaling_multi_cluster) is the same problem seen from Teleport.
- [Shai Almog on debugging containers with kubectl debug](https://www.conf42.com/Cloud_Native_2023_Shai_Almog_debugging_containers_kubectl_debug_observabilit) is what you do once you are connected.

[Watch Sai Sandeep's talk](https://www.conf42.com/Cloud_Native_2025_Sai_Sandeep_Ogety_kubernetes_connectivity_cli)

[Watch the talk on YouTube](https://youtu.be/3myWump8Ruc).

## Watch the talk

[Simplifying Kubernetes Connectivity With a Powerful CLI for SRE's](https://www.conf42.com/Cloud_Native_2025_Sai_Sandeep_Ogety_kubernetes_connectivity_cli) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

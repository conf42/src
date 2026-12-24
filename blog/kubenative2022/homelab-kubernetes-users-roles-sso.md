# Kubernetes has no users, and your homelab still needs them

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/kubenative2022/homelab-kubernetes-users-roles-sso

In short: Matt Williams (Infra) at Conf42 Kube Native 2022 on least privilege in a homelab Kubernetes cluster, from kubeconfig certs to SSO with Infra

Everything in Kubernetes is a resource, except the users. At Conf42 Kube Native 2022, Matt Williams, Evangelist at Infra, argues that even a homelab cluster made of a 2011 Mac Mini and a few Raspberry Pis deserves users, roles and single sign-on, shows how tedious that is with the built-in tooling, and then demos Infra, his employer's open-source tool, doing it in a few minutes.

The real title, he admits up front, should have been: why would I want single sign-on, or roles, or users? And the whole talk is about Kubernetes.

## What is a homelab, anyway?

Whatever you have. Williams is refreshingly unglamorous about it: no rack required. His first lab was a used Cisco 2600 with analog phone cards for learning fax over IP, which he says sounded like a jet engine. Today's is a Mac Mini as the workhorse, a Raspberry Pi by the utility sink next to a fly swatter, Proxmox for virtualisation, TrueNAS, Portainer, and a stack of clusters on minikube, kind, MicroK8s and k3s. Home Assistant runs the lights and an old iPad on the wall shows which bins the trash trucks take this week. Free tiers across AWS, Azure, Google Cloud and Oracle Cloud round it out, and his AWS bill is about $0.53 a month.

The limit, he says, is your budget and maybe the approval levels of your significant other.

## Why bother with roles at home?

Kubernetes lets a hodgepodge of machines act as one cluster, so he deploys every side project and every tool he finds online the same way. That is also the risk: if one of those tools gets compromised while running as admin, it can reach the secrets and data of everything else on the cluster.

Matt Williams said at Conf42 Kube Native 2022: "Kubernetes is just remote execution as a service."

If everything shares the same credentials, one compromised job or user compromises the whole environment. At work there is the other case: a user who is fired, not hacked, and still holds admin.

## What a user really is

There is no user resource. A user is a signed certificate in a kubeconfig file, which holds clusters, users and the contexts that link them. A role is a set of resources and verbs; his example ClusterRole, marketing-dev, allows get, watch and list on pods.

Creating a user by hand is not hard, just tedious: generate a key with openssl, create a certificate signing request, submit it to the cluster, approve it with kubectl certificate approve, fetch the signed cert, build a kubeconfig and distribute it. Then, because possession of the cert is access, repeat that every five to 30 minutes so a removed user really loses access. That is how teams end up giving everyone admin.

There is prior art for automating it: a script by Brendan Burns, one of the creators of Kubernetes. It runs the same steps but skips the hardest part, distributing the config file.

## The Infra demo

The second half is a vendor demo, clearly labelled as such. Infra is open source and free, self-hosted or as Infra Cloud, which was in beta at the time. Williams installs the Infra server on Docker Desktop with a Helm chart and a small values file defining one admin user (password password, which he notes you would never do outside a demo). He then installs a connector per cluster with an access key, adds a user and a dev group, grants the group view on the whole cluster and gives one user exec on the default namespace.

On the terminal, infra login writes the clusters, contexts and user into the kubeconfig, and infra list shows exactly which roles a user holds where. The connector adds exec, port-forward and logs roles on top of Kubernetes defaults like view, and any custom role becomes grantable once it carries the Infra label. In real setups users and groups come from an OIDC provider such as Okta, Google or Azure AD instead of being typed in.

## Who should watch

Anyone with a home or team cluster where every kubeconfig is cluster-admin. The first half, on what users and roles are in Kubernetes and why hand-rolled certs do not scale, is useful whatever tool you pick; the second half shows one tool.

## Related Conf42 talks

- Graziano Casto on [policy, RBAC and authorization](https://www.conf42.com/DevSecOps_2024_Graziano_Casto_policy_rbac_authorization) at Conf42 DevSecOps 2024.
- Federico Maggi on [RBAC for distributed applications with OPA](https://www.conf42.com/Cloud_Native_2022_Federico_Maggi_distributed_application_rbac_opa).
- Mofizur Rahman's [Kubernetes security jumpstart](https://www.conf42.com/Cloud_Native_2021_Mofizur_Rahman_kubernetes_security_jumpstart).

[Watch Matt Williams's talk](https://www.conf42.com/Kube_Native_2022_Matt_Williams_homelab_sso)

[Watch the talk on YouTube](https://youtu.be/dhzREpvTdpw).

## Watch the talk

[It's My Homelab, Why Would I Want SSO?](https://www.conf42.com/Kube_Native_2022_Matt_Williams_homelab_sso) at Conf42 Kube Native 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

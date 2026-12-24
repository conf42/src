# Flux or Argo CD? Both deploy 200 apps in 90 seconds, so pick by model

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/devops2023/flux-vs-argo-cd-model-not-speed

In short: Ismael Hommani and Clement Loiselet (WeScale) at Conf42 DevOps 2023 compare Flux and Argo CD by model, user experience and a 200-deployment benchmark

Flux and Argo CD answer the same question, how to do GitOps on Kubernetes, with very different philosophies, and that difference should drive your choice more than speed. Ismael Hommani and Clement Loiselet of WeScale, who run both in production, made that case at Conf42 DevOps 2023: their benchmark found both tools deploy roughly 1,400 objects in about a minute and a half, while Argo CD used close to three times Flux's memory day to day.

They open with one firm rule, which Hommani said at Conf42 DevOps 2023: "we strongly discourage you to install both on Kubernetes cluster."

## Why GitOps at all?

The classic push pipeline imperatively describes how to deploy, needs kubectl and cluster credentials inside the CI runtime, and has to be rewired for every new platform. GitOps flips that: an agent in the cluster pulls declared state from Git and reconciles it. No deployment tooling or secrets in the pipeline, and Git permissions become the collaboration model between dev and ops. Kubernetes suits it because it is already declarative and runs reconciliation loops.

## How do the models differ?

Both tools are operators, but they model GitOps differently.

**Flux** is a set of small CRDs from the GitOps Toolkit. Sources say where to watch: GitRepository, Bucket, OCI repositories, HelmRepository and HelmChart. A Kustomization says which path in a source to apply; a HelmRelease wraps a Helm release. Kustomizations can contain further sources, so the cluster's state becomes a directed acyclic graph, with explicit dependsOn ordering between objects of the same kind. Create a cycle and the Kustomization at its origin fails to sync.

**Argo CD** centres on one CRD, the Application: sources (plain YAML, Kustomize, Helm, Jsonnet, plus config management plugins) and a destination cluster, which need not be the one Argo CD runs on. Applications can point to other Applications (the app-of-apps pattern), sync phases can run hook jobs such as creating a database before a sync, and AppProjects group applications with permissions and allowed namespaces, clusters and resource kinds.

Hommani's summary: Flux is keep-it-simple, built from things a Kubernetes person already knows, while Argo CD adds a logical layer that makes Kubernetes an implementation detail, which suits developers who don't care about Kubernetes and explains why it ships with a UI.

The same split shows up in fleets and tenancy. Argo CD is multi-cluster and multi-tenant by design, with AppProjects, RBAC and SSO in its UI. Flux needs an instance per cluster, though a central root repository holding every installation's source can manage them all; tenants are emulated with Kubernetes RBAC plus Git provider permissions on per-tenant repositories.

## What is each like to run?

Loiselet took the user-experience half. Flux installs via its CLI bootstrap or Terraform and syncs from a root repository from the start, including its own manifests, so you can pre-load a repo and stand up a pre-production cluster from production's manifests fast. Developers need only Git: "They only need to know about a git commit git revert." There's no UI out of the box (Grafana dashboards or the separately installed Weaveworks web UI fill the gap), and no safety net: delete a manifest in Git and it's gone from the cluster.

Argo CD installs with Helm or plain manifests, needs no initial repository, and comes in HA, non-HA and core-only (no UI) flavours; he recommends non-HA. It doesn't manage itself. Configuring an Application has many options, but the web UI helps, and the defaults are cautious: it won't prune removed resources unless told to, and syncs can require a manual button press, handy for production.

One warning applies to both: using a GitOps tool to upgrade itself is risky, because a broken upgrade leaves nothing to revert with. Use a second tool, and read the release notes.

## The benchmark

On AWS EKS with five t3.large nodes, they deployed 200 deployments (one pod each, roughly 1,400 Kubernetes objects) from 100 Git repositories and 100 Helm releases, comparing Argo CD 2.6.0 (non-HA) with Flux 0.38.3, core components only:

| Phase | Argo CD | Flux |
|---|---|---|
| Idle | 240 MiB | 300 MiB |
| Initial sync | 3.9 CPU, 2.2 GiB | 2 CPU, 1.2 GiB |
| Day to day | 0.3 CPU, 1.4 GiB | 0.3 CPU, 500 MiB |

Both took about 1 minute 30 seconds to deploy everything. The day-to-day row matters most, since that is where the tools spend almost all their time. They attribute Argo CD's appetite to its do-everything Application design and note that its memory grows with the number of objects tracked.

## So which one?

Argo CD if you want manual gates before production, a rich UI for developers, and defaults that won't delete things by accident. Flux if your users know Kubernetes well, understand that Git changes hit the cluster directly, and Git plus Kubernetes RBAC is enough.

## Related Conf42 talks

- Utibeabasi Umanah on [GitOps with Argo CD](https://www.conf42.com/Kube_Native_2022_Utibeabasi_Umanah_gitops_argocd) at Conf42 Kube Native 2022.
- Leonardo Murillo on [multicloud GitOps with Crossplane and Flux 2](https://www.conf42.com/Cloud_Native_2021_Leonardo_Murillo_gitops_multicloud_crossplane_flux2) at Conf42 Cloud Native 2021.
- Gianluca Mardente on [managing Kubernetes add-ons across clusters with Sveltos](https://www.conf42.com/DevOps_2023_Gianluca_Mardente_kubernetes_addons_multiple_cluster_runtime_state), from the same event.

[Watch Ismael Hommani and Clement Loiselet's talk](https://www.conf42.com/DevOps_2023_Ismael_Hommani_Clement_Loiselet_flux_argocd)

[Watch the talk on YouTube](https://youtu.be/IDIzO55Mz5g).

## Watch the talk

[Flux or ArgoCD, which one to choose ?](https://www.conf42.com/DevOps_2023_Ismael_Hommani_Clement_Loiselet_flux_argocd) at Conf42 DevOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

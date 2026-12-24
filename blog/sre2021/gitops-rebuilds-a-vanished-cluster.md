# Terraform brought the cluster back; GitOps would have brought the apps

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/sre2021/gitops-rebuilds-a-vanished-cluster

In short: Ricardo Castro (FARFETCH) at Conf42 Site Reliability Engineering 2021 on GitOps principles, Flux, Argo CD and Jenkins X, and rebuilding a cluster from git

The story starts with a reviewed pull request and a production Kubernetes cluster that disappeared. At Conf42 Site Reliability Engineering 2021, Ricardo Castro, Senior Site Reliability Engineer at FARFETCH, uses that outage to explain GitOps: Terraform rebuilt the cluster, but getting the applications back exposed a disabled pipeline, a deploy that reported success on an app that did not work, and manual changes only one team remembered. GitOps closes that gap by making git the single source of truth for everything running in the cluster.

Despite the yea-or-nay title, this is a yea: a gentle introduction to the principles, a short survey of tools, and a live Flux demo, not a debate.

## What makes something GitOps?

Ricardo lists four principles. The whole system is described declaratively:

> "declarative means that the configuration is guaranteed by a set of facts instead of a set of instructions"

Ricardo Castro said that at Conf42 Site Reliability Engineering 2021. Instead of launching a server, installing a package and starting a service, you declare the state you want. Second, the canonical desired state is versioned in git, so a rollback is a `git revert` and signed commits show who changed what. Third, approved changes are applied automatically, so nobody outside the cluster needs credentials to deploy. Fourth, software agents check that reality matches the repo, alert on drift (for example to Slack) and can reconcile it.

The benefits he claims follow from those: faster deploys, developers who push code instead of containers and can be productive without knowing Kubernetes internals, a free audit trail for compliance, and a shorter recovery after a meltdown, because the whole system can be rebuilt from one place.

## Flux, Argo CD or Jenkins X?

All three watch one or more git repositories and apply what they find to Kubernetes, and all support Helm and Kustomize:

- **Flux**, from Weaveworks, the company that coined the term GitOps, keeps clusters in sync with sources of configuration.
- **Argo CD** works the same way at a high level but comes with a UI and more integrations out of the box.
- **Jenkins X** is, in his words, the next evolution of a tool that has had a bad reputation for years, rebuilt for the cloud with GitOps pipelines and preview environments.

In a typical pipeline, a merged PR builds an image and pushes it to a registry, a tool commits the new version to the config repo, and the in-cluster agent picks it up and deploys it.

## What does the demo show?

He creates a local cluster and bootstraps Flux against a repo whose staging cluster folder declares a `GitRepository` source pointing at the podinfo sample app, plus three Kustomizations for the web app: a common one (namespace, service account), a backend and a frontend. The interesting bit is `dependsOn`: the backend waits for common, the frontend waits for the backend, and Flux's kustomize-controller applies them in order. A port-forward later, podinfo answers and exposes Prometheus metrics. That is the missing half of his opening story: point a fresh cluster at the repo and it rebuilds itself.

## What about secrets, Terraform, and push versus pull?

Three questions he says always come up:

- **Secrets.** Encrypt them and keep them next to the code with Sealed Secrets or SOPS, decrypted by an in-cluster agent, or fetch them at runtime with the Vault Agent Sidecar Injector.
- **GitOps versus infrastructure as code.** IaC usually manages infrastructure only, and its source of truth is sometimes split between a git repo and a database. GitOps can manage the entire cloud native stack.
- **Push versus pull.** Agents pull changes from git, so you never open the cluster to an outside tool or person. That is a real security win.

## Who should watch

Teams with infrastructure as code but hand-maintained deploy pipelines, which describes the start of his story. If you already run Flux or Argo CD, you will know most of it; if you are deciding whether to start, it is a well-paced introduction.

Related Conf42 talks: [Leonardo Murillo on multi-cloud GitOps with Crossplane and Flux 2](https://www.conf42.com/Cloud_Native_2021_Leonardo_Murillo_gitops_multicloud_crossplane_flux2), [Ismael Hommani and Clement Loiselet comparing Flux and Argo CD](https://www.conf42.com/DevOps_2023_Ismael_Hommani_Clement_Loiselet_flux_argocd), and from the same conference [Dewan Ahmed on deploying to many clusters with ApplicationSets](https://www.conf42.com/Site_Reliability_Engineering_2021_Dewan_Ahmed_deploy_applications_clusters_appset).

[Watch Ricardo Castro's talk](https://www.conf42.com/Site_Reliability_Engineering_2021_Ricardo_Castro_GitOps)

[Watch the talk on YouTube](https://youtu.be/F8D5GfDU_gA).

## Watch the talk

[GitOps: yea or nay?](https://www.conf42.com/Site_Reliability_Engineering_2021_Ricardo_Castro_GitOps) at Conf42 Site Reliability Engineering 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

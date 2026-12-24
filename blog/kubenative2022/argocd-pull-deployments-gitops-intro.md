# Why your CI server shouldn't hold the keys to your cluster

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/kubenative2022/argocd-pull-deployments-gitops-intro

In short: Utibeabasi Umanah (Matrica Labs) at Conf42 Kube Native 2022 on GitOps with Argo CD, pull-based deploys and catching configuration drift

Everyone has changed something in a cluster by hand and forgotten about it. At Conf42 Kube Native 2022, Utibeabasi Umanah, DevOps Engineer at Matrica Labs, gives a compact introduction to GitOps with Argo CD, and the most useful idea in it is about security, not convenience: a pull-based deployment means your CI server no longer needs credentials to your Kubernetes cluster.

This is a short, first-steps talk, about ten minutes, aimed at engineers who have heard the word GitOps and want the shape of it before trying it.

## What is GitOps, in one paragraph?

A continuous delivery strategy where infrastructure and application configuration are defined as code and stored in a version control system such as Git, which becomes the single source of truth: whatever the repository defines is what runs. Umanah lists the payoffs as faster and safer deployments, easy rollbacks, better traceability and an easy way to eliminate configuration drift. Argo CD, Flux CD and Jenkins X are the common tools; the talk sticks to Argo CD.

## Push versus pull

In a push setup, a CI/CD pipeline builds the app and then runs kubectl against the cluster to deploy it. Jenkins is the example, and Jenkins therefore needs access to the cluster.

Utibeabasi Umanah said at Conf42 Kube Native 2022: "But this isn't entirely safe because let's say your Jenkins server gets hacked, the hacker would have access to your cluster."

In a pull setup, software running inside the cluster watches the Git repository and redeploys when it changes. Nothing outside needs cluster credentials. That is the model Argo CD implements.

## How does Argo CD work?

Argo CD runs as a Kubernetes controller. It continuously compares the live state of each application with the desired state in Git; an application that deviates is marked OutOfSync, and Argo CD shows the difference and syncs it back, manually or automatically. Bump an image version in the repo and the change reaches the cluster without anyone running kubectl.

The features Umanah walks through:

- Kustomize, Helm, Jsonnet and plain YAML as sources; Argo CD renders the right manifests from whatever you have.
- One Argo CD installation deploying to multiple clusters.
- Basic username and password auth by default, with SSO via OIDC, OAuth2, LDAP, SAML 2.0, GitHub, GitLab, Microsoft and LinkedIn.
- Rollback, or roll anywhere, to any configuration committed to Git.
- Health status of deployed resources, automated drift detection and visualisation.
- A web UI and a CLI for automation and CI integration.
- Webhooks from GitHub, Bitbucket and GitLab, and parameter overrides, for example Helm values.

## The quick look

The demo is a tour of the Argo CD web UI with three applications: one created from the CLI, a declarative one and a Helm demo. Argo CD flags one as out of sync, meaning the cluster does not match the repo, and offers a manual sync, while the other two show healthy. From the same UI you can create applications, roll back and sync; the CLI does the same from a terminal.

## Who should watch

Engineers new to GitOps who want the vocabulary (desired state, drift, OutOfSync, push versus pull) in ten minutes. If you already run Argo CD, the related talks below go further, from Flux comparisons to event-driven microservices.

## Related Conf42 talks

- Ismael Hommani and Clement Loiselet on [Flux and Argo CD](https://www.conf42.com/DevOps_2023_Ismael_Hommani_Clement_Loiselet_flux_argocd) at Conf42 DevOps 2023.
- Ramesh Patel on [Argo CD for Kubernetes event-based microservices](https://www.conf42.com/Cloud_Native_2022_Ramesh_Patel_argo_cd_kubernetes_event_based_microservices).
- Leonardo Murillo on [multicloud GitOps with Crossplane and Flux 2](https://www.conf42.com/Cloud_Native_2021_Leonardo_Murillo_gitops_multicloud_crossplane_flux2).

[Watch Utibeabasi Umanah's talk](https://www.conf42.com/Kube_Native_2022_Utibeabasi_Umanah_gitops_argocd)

[Watch the talk on YouTube](https://youtu.be/PNa75WMD6Gg).

## Watch the talk

[GitOps, Kubernetes and ArgoCD](https://www.conf42.com/Kube_Native_2022_Utibeabasi_Umanah_gitops_argocd) at Conf42 Kube Native 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

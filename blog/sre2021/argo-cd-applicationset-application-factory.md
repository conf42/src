# Argo CD ApplicationSet is a factory for Applications, and nothing more

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/sre2021/argo-cd-applicationset-application-factory

In short: Dewan Ahmed (Red Hat) at Conf42 Site Reliability Engineering 2021 on Argo CD ApplicationSet generators deploying many apps to many clusters from one resource

One Argo CD Application maps one Git path to one cluster. That stops scaling the day you have a second cluster or a monorepo. At Conf42 Site Reliability Engineering 2021, Dewan Ahmed, Developer Advocate at Red Hat, starts from GitOps first principles, demos plain Argo CD on OpenShift, and then shows how the ApplicationSet controller generates whole fleets of Applications from one templated resource, using the list and Git directory generators.

## What does GitOps on Kubernetes actually need?

He borrows a one-slide definition: Git is the single source of truth, Git is the single place where you operate (create, update, destroy environments), and every change is observable and verifiable. The bill of materials is Git repos, clusters, an optional manifest generator such as Kustomize, a CI tool, and a way to group Kubernetes resources. With one firm rule attached: CI servers should not do CD, because orchestrating direct cluster updates as CI jobs is an anti-pattern.

Argo CD, which started at Intuit and has contributions from IBM, Red Hat and others, is a Kubernetes controller that compares the live state against the desired state in Git. The case for it: developers deploy with the git push they already know, SSO through OIDC or OAuth2, multi-tenancy and RBAC, audit trails, rollback as a matter of returning to a commit, and `argocd app diff` to see drift. Resource hooks let you run scripts before, during and after a sync for deployments more complex than a rolling update.

## What does the Argo CD demo show?

On OpenShift, the Red Hat OpenShift GitOps operator installs an Argo CD instance and the ApplicationSet controller out of the box. He creates an Application pointing at a Kustomize nginx path, syncs it manually, then bumps replicas from one to three with a direct push to main. The app turns out of sync, the diff shows the replica count, one click fixes it.

The second run uses automated sync with prune and self-heal. He deletes the service with `oc delete service` and it simply comes back; the app never even shows as out of sync. Prune is the mirror image: delete a resource from Git and Argo CD removes it from the cluster.

## So what is an ApplicationSet?

The questions it answers: how do you deploy Applications to many clusters at once, deploy many Applications from a single monorepo, let unprivileged cluster users deploy, and do all of that from a single custom resource? An ApplicationSet holds a template that looks like a normal Application spec plus generators that produce parameters to fill it. A list generator with three entries of cluster name and URL yields three Applications; adding a cluster means adding a list entry.

Dewan Ahmed said at Conf42 Site Reliability Engineering 2021: "The application set controller can thus be thought of as an application factory, taking an application set resource as input and outputting one or more Argo CD application resources that correspond to the parameters of that set."

The scoping matters for anyone worried about blast radius. The controller only creates, updates and deletes Application resources in the Argo CD namespace. It does not touch other Kubernetes resources, does not connect to clusters (they must already be registered in Argo CD) and does not work in other namespaces. Argo CD still does the actual deploying. The generator list in his slides: list, cluster, Git (directory and file), matrix, SCM provider and cluster decision resource.

## What does the multi-cluster demo look like?

Remote clusters can only be added through the CLI, not the UI: `argocd login` (which, he warns, is picky about the URL, so drop the https), then `argocd cluster add` with the remote context, which creates a service account, cluster role and binding on the remote side. The list generator then deploys a guestbook app to the local cluster and an engineering-prod remote cluster. Delete one of the generated Applications and the controller recreates it, which is the point.

The Git directory generator takes every folder under a path, here Helm, Jsonnet and Kustomize versions of guestbook, and produces one Application each. On OpenShift, target namespaces need creating up front with the managed-by label so OpenShift GitOps may deploy into them. A matrix generator example is in his demo repository, written for vanilla Kubernetes.

## Who should watch

Teams already on Argo CD who are copy-pasting Application manifests per cluster, and anyone new to GitOps who wants a clean 101 followed by the multi-cluster step. OpenShift users get the operator-specific details as a bonus.

## Related Conf42 talks

- Ricardo Castro on [GitOps](https://www.conf42.com/Site_Reliability_Engineering_2021_Ricardo_Castro_GitOps) at the same event.
- Yuriy Bezsonov on [multi-cluster Kubernetes with GitOps](https://www.conf42.com/Kube_Native_2024_Yuriy_Bezsonov_multicluster_kubernetes_gitops).
- Ismael Hommani and Clement Loiselet on [Flux and Argo CD](https://www.conf42.com/DevOps_2023_Ismael_Hommani_Clement_Loiselet_flux_argocd).

[Watch Dewan Ahmed's talk](https://www.conf42.com/Site_Reliability_Engineering_2021_Dewan_Ahmed_deploy_applications_clusters_appset)

[Watch the talk on YouTube](https://youtu.be/Lx2hd_lbhxY).

## Watch the talk

[Deploy N applications to N clusters using Argo CD ApplicationSet](https://www.conf42.com/Site_Reliability_Engineering_2021_Dewan_Ahmed_deploy_applications_clusters_appset) at Conf42 Site Reliability Engineering 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

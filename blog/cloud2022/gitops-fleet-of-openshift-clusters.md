# A Kubernetes cluster is a bunch of YAML, so manage the fleet from Git

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/cloud2022/gitops-fleet-of-openshift-clusters

In short: JJ Asghar (IBM) at Conf42 Cloud Native 2022 on GitOps for fleets of Kubernetes and OpenShift clusters, pull versus push, and a live Argo CD demo

Everyone was told to run one big cluster with namespaces, and almost everyone ended up with separate dev, QA and production clusters on different clouds anyway. At Conf42 Cloud Native 2022, JJ Asghar, Developer Advocate at IBM, made the case that GitOps is how you keep that sprawl consistent, explained why pull beats push, and installed Argo CD live on an OpenShift cluster to prove the point. His summary: GitOps is the CD half that most teams claiming CI/CD never finished.

## CI is standard, CD is not

He separates the two terms people say in one breath. Continuous integration is everywhere: GitHub Actions, Travis, CircleCI, low overhead, peace of mind. Continuous delivery is a mature process most teams have not reached, where green tests on main mean the code simply goes out. In his framing, GitOps is that missing CD portion, applied to cluster configuration as well as applications.

He is blunt that it is not something you dip a toe into. When you choose GitOps you change your deployment process and mechanisms completely, which is also what buys you a true history of every deployment.

## Why should a cluster pull instead of being pushed to?

A traditional pipeline pushes the new build to the servers. GitOps flips that: an agent inside the cluster polls the Git repository and pulls changes in at its own rate. The consequences he draws out:

- Your application has to tolerate being updated at any time, which is an engineering problem and a reason to keep QA in the loop.
- Air-gapped clusters become possible: the agent pulls from a security-scanned cache instead of the open internet.
- A pull can refuse to apply a change that breaks things, where a push lands on top of whatever is running.

JJ Asghar said at Conf42 Cloud Native 2022: "Because what is a Kubernetes cluster but a bunch of yaml." Which makes fleet management a text-editing problem with an audit trail.

## Flux, Jenkins X or Argo CD?

He names three tools. Flux CD is the lightweight, CLI-based one he calls the granddaddy of them all, and he is impressed by it. Jenkins X is the next generation of the Jenkins ecosystem, a natural fit if you already live there, but prescriptive about how you work. Argo CD is the one that made GitOps click for him, so the demo uses it.

## Two commands and a link to Google

Installing Argo CD on his 17-day-old OpenShift cluster is a namespace plus one `kubectl apply` of the stable manifests. JJ Asghar said at Conf42 Cloud Native 2022: "Argo CD is just two commands, which is always fun." It does not need to be exposed to the internet; he reaches the UI through a port forward. By default it gets cluster-admin rights, worth knowing before you copy the demo into production.

The use case is deliberately small: a ConsoleLink resource, managed with Kustomize, that adds a menu link in the OpenShift console. He creates an Argo CD application against his GitOps tutorial repository with automatic sync and self-heal, syncs it, and the link to Google appears. He edits the YAML in Git to point at Bing, Argo CD flags the app out of sync, and the change lands. On a fleet, every cluster running Argo CD with that configuration would pick it up without anyone logging in, which is the point he wants you to imagine at scale: an internal privacy page or a logo change across every cluster.

He ran out of time for the second demo, a small Flask app in the same repository, and points to Christian Hernandez's Argo CD tutorials at Red Hat, on which his own repository is based.

## Is GitOps DevOps 2.0?

No, he says. GitOps is a natural progression with real strengths, and he believes it will be how fleets of clusters are maintained, but DevOps covers much more than keeping infrastructure in line. The lesson he carries over from configuration management is consistency: developers touching many clusters expect the same interface and the same things installed on each.

## Who should watch

Teams with two or more clusters who still deploy by pushing from CI, and OpenShift users who want to see Argo CD on their platform. It is an introduction with a live, unrehearsed install, small demo and all.

## Related Conf42 talks

- Jim Sheldon on [Terraform and GitOps for Kubernetes](https://www.conf42.com/Cloud_Native_2022_Jim_Sheldon_terraform_gitops_kubernetes_manage_infrastructure_aac) at the same event.
- Ismael Hommani and Clement Loiselet comparing [Flux and Argo CD](https://www.conf42.com/DevOps_2023_Ismael_Hommani_Clement_Loiselet_flux_argocd) at Conf42 DevOps 2023.
- Yuriy Bezsonov on [multi-cluster Kubernetes with GitOps](https://www.conf42.com/Kube_Native_2024_Yuriy_Bezsonov_multicluster_kubernetes_gitops) at Conf42 Kube Native 2024.

[Watch JJ Asghar's talk](https://www.conf42.com/Cloud_Native_2022_JJ_Asghar_leveraging_gitops_wrangle_clusters_projects)

[Watch the talk on YouTube](https://youtu.be/LeMzz9qJtbY).

## Watch the talk

[Taking a step back and leveraging GitOps to wrangle your clusters and projects](https://www.conf42.com/Cloud_Native_2022_JJ_Asghar_leveraging_gitops_wrangle_clusters_projects) at Conf42 Cloud Native 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

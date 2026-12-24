# A production-ready Kubernetes stack from Terraform plus Argo CD app of apps

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/devops2023/production-kubernetes-from-one-terraform-apply

In short: Abhimanyu Selvan (DigitalOcean) at Conf42 DevOps 2023 on Kubernetes Bootstrapper, Terraform and Argo CD wiring a day-two-ready cluster

A bare Kubernetes cluster is the easy part. The ingress controller, certificates, runtime security, metrics and alerting that make it production-ready are where teams lose a week picking tools from the CNCF catalogue. At Conf42 DevOps 2023, Abhimanyu Selvan, Senior Developer Advocate at DigitalOcean, demoed Kubernetes Bootstrapper, an open source framework that gets from nothing to a cluster ready for day two operations in three steps: Terraform for the infrastructure, Argo CD for everything installed on it, and Robusta for observability.

It is a demo talk, almost entirely in the terminal and the Argo CD UI, and it delivers on the title.

## Why bother with a bootstrapper?

Selvan starts with the problem anyone who has scrolled the CNCF cloud native map knows: it does not fit on one screen. A production stack needs infrastructure, security, authentication, observability, releases and deployments, and every one of those has a dozen candidate tools. Picking them and making them work together as one package is the real cost. The bootstrapper's answer is a curated set of battle-tested open source apps that are easy to enable or disable, wired together so the result works on the first apply.

## Step one: Terraform builds the cluster and installs Argo CD

The repository has an infrastructure directory with Terraform modules for DigitalOcean. You copy the sample variables file, adjust the cluster configuration, then plan and apply. The plan spins up a Kubernetes cluster, a DigitalOcean container registry, and installs Argo CD automatically. Once it finishes, the cluster ID is printed in the terminal; update your kubecontext and k9s shows a cluster with Argo CD already running.

## Step two: one parent app installs the rest

This is the core of the design. Argo CD's documented cluster bootstrapping pattern, app of apps, uses a parent application (here called bootstrap) that declares child apps beneath it. The project structures it as a Helm chart, so a single values file carries flags to enable or disable each component. In the demo the children are cert-manager, Let's Encrypt, the metrics server, Traefik as the ingress controller and the Trivy operator for runtime security.

Selvan is firm about the workflow this implies. Argo CD watches the repository, so a change only happens when it is pushed to the branch Argo CD tracks. Abhimanyu Selvan said at Conf42 DevOps 2023: "So whatever is in git is going to be synchronized with your cluster." Flip a flag locally and forget to push, and nothing changes. The payoff is an audit trail of who committed what, with Git as the source of truth.

In the Argo CD UI the bootstrap project fans out into a bootstrap resources app (ingress resources and certificates) plus each child, all synced and healthy.

## Step three: observability with Robusta

The last piece is Robusta, an open source Kubernetes monitoring automation platform that ships with the Prometheus stack and Grafana dashboards. Running `robusta gen config` walks through an interactive setup, including a Slack integration and whether to install kube-prometheus-stack, and writes a generated values file used for the Helm install. Once deployed, Grafana dashboards are there out of the box and cluster warnings land in a Slack channel.

## Who should watch

Engineers who need a sane default Kubernetes stack on DigitalOcean, or anyone who wants to see the Argo CD app of apps pattern driven by Helm value flags end to end. It assumes basic Kubernetes and Terraform knowledge. If you already run a mature GitOps platform, this is a quick reference rather than new ideas; if you are on another cloud, the Argo CD half carries over and the Terraform half needs rewriting.

## Related Conf42 talks

- Ismael Hommani and Clement Loiselet comparing [Flux and Argo CD](https://www.conf42.com/DevOps_2023_Ismael_Hommani_Clement_Loiselet_flux_argocd) at the same event.
- Roberth Strand on [GitOps with Terraform and Kubernetes](https://www.conf42.com/DevOps_2023_Roberth_Strand_achieve_gitops_terraform_kubernetes), also at Conf42 DevOps 2023.
- Utibeabasi Umanah on [GitOps with Argo CD](https://www.conf42.com/Kube_Native_2022_Utibeabasi_Umanah_gitops_argocd) at Conf42 Kube Native 2022.

[Watch Abhimanyu Selvan's talk](https://www.conf42.com/DevOps_2023_Abhimanyu_Selvan_productionready__kubernetes_cluster_in_10)

[Watch the talk on YouTube](https://youtu.be/PZbznVnPKqY).

## Watch the talk

[Set Up a “Production-Ready” Kubernetes Cluster in 10 Minutes](https://www.conf42.com/DevOps_2023_Abhimanyu_Selvan_productionready__kubernetes_cluster_in_10) at Conf42 DevOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

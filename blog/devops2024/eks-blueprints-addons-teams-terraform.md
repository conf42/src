# EKS Blueprints turns add-ons and team access into Terraform flags

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/devops2024/eks-blueprints-addons-teams-terraform

In short: Samuel Baruffi (AWS) at Conf42 DevOps 2024 on bootstrapping EKS clusters with add-ons, teams and namespaces using EKS Blueprints

Creating an EKS cluster is the easy afternoon. The weeks go on everything after: metrics server, cert-manager, a load balancer controller, GitOps tooling, and a permissions model for every team, repeated across dev, test and production. At Conf42 DevOps 2024, [Samuel Baruffi](https://www.conf42.com/DevOps_2024_Samuel_Baruffi_bootstrapping_clusters_eks_blueprints), Senior Solutions Architect at AWS, showed how EKS Blueprints, AWS's open source framework for Terraform and CDK, collapses that bootstrap work into a few lines of infrastructure as code per add-on and team.

Honest scope: this is an AWS architect presenting an AWS project. The first half is a Kubernetes and EKS refresher; the Terraform demo is the useful part.

## Why is a bare cluster not enough?

He walks a "Kubernetes journey" of decisions. Choose an orchestrator: EKS gives you a managed, single-tenant control plane spread across availability zones, with etcd replicated, a 99.95% SLA, automatic scaling of control plane instances and managed upgrades. It runs in AWS regions, Local Zones, Wavelength and Outposts, with EKS Anywhere for your own data centre.

Choose a data plane: Fargate for serverless pods, or EC2 via managed node groups (AWS handles the scaling group and eases upgrades), self-managed node groups (rarely worth it, in his view), or Karpenter, which he calls probably the best option for everyone. The key difference he draws: a node group is pinned to one instance type family, while Karpenter can mix EC2 types at once, picking spot or on-demand with cost, performance and availability in mind.

Then comes the part that hurts. A cluster on its own is not very useful without add-ons, and the CNCF ecosystem is enormous. "There is no shortage of amazing tooling that can be deployed within the Kubernetes ecosystem," Samuel Baruffi said at Conf42 DevOps 2024. The catch is that there is no guide for putting it together. Install Prometheus, Grafana and OPA by hand from each project's repo and you can spend days or weeks on one cluster, before day-two questions like who gets admin, who gets read-only, and how you replicate it to a dozen more clusters.

## What does EKS Blueprints give you?

Four things, by his list:

- **Cluster management**: VPC, security groups and the cluster itself built to AWS best practice, replicable across accounts and regions, into a new or existing VPC, on Amazon Linux, Bottlerocket or Fargate.
- **Add-on management**: out-of-the-box integrations, from Argo CD, Flux, CoreDNS and External DNS to Cluster Autoscaler, Prometheus and Grafana, plus the AWS resources each one needs. Enabling metrics server and Kubecost is two lines.
- **Team management**: distinct teams for platform admins and application owners, with namespace-scoped access.
- **Workload management**: GitOps with Argo CD or Flux, so application teams onboard new workloads through a pull request.

Both Terraform and CDK flavours are open source, each has a step-by-step AWS workshop, and the repositories ship patterns for common setups: fully private clusters, IPv6, Karpenter, EFS shared storage, EMR on EKS, Airflow and an observability stack with ADOT, OpenSearch and Amazon Managed Prometheus.

## The demo: uncomment, apply, done

The Terraform template uses the official EKS module (Kubernetes 1.27 in the demo) with a new VPC and a managed node group of m5.large instances, minimum one, maximum five, desired two. The add-ons block enables the official EKS add-ons (EBS CSI driver, CoreDNS, VPC CNI, kube-proxy) plus metrics server and cert-manager. A cluster build takes 15 to 20 minutes or more, so it was pre-deployed.

Teams are where it gets interesting. An admin team gets full access. Two dev teams, red and blue, each get a namespace with labels, resource quotas and limit ranges for pods, persistent volume claims and containers, and they are deliberately read-only. Writes are meant to come from the GitOps tool, not from developers with kubectl.

To add the AWS Load Balancer Controller, he uncomments one line and reruns Terraform; the controller's pods appear within seconds. As admin he deploys an Nginx Deployment with three pods, a ClusterIP service and an internet-facing ingress into the team-blue namespace, and an Application Load Balancer is provisioned with all three pods healthy in its target group. Switching kubectl context to the team-blue developer role, listing everything across namespaces returns a wall of forbidden errors, while pods and ingress in team-blue are visible. The Nginx page loads through the load balancer.

## Who should watch

Platform teams standing up more than a couple of EKS clusters, and anyone who has hand-rolled add-on installs and namespace RBAC and wants to compare notes with AWS's own defaults. If you already run a mature cluster factory, the patterns list may still save you a search.

## Related Conf42 talks

- Samuel Baruffi on [EKS clusters with Karpenter](https://www.conf42.com/Cloud_Native_2023_Samuel_Baruffi_aws_eks_cluster_karpenter) at Conf42 Cloud Native 2023.
- Rohit Mishra on [Kubernetes operators and control loops](https://www.conf42.com/DevOps_2024_Rohit_Mishra_deepdive_kubernetes_operators) at Conf42 DevOps 2024.
- Ismael Hommani and Clement Loiselet on [Flux and Argo CD](https://www.conf42.com/DevOps_2023_Ismael_Hommani_Clement_Loiselet_flux_argocd) at Conf42 DevOps 2023.

[Watch the talk on YouTube](https://youtu.be/2qVAe8ypkUY).

## Watch the talk

[Bootstrapping Clusters with EKS Blueprints](https://www.conf42.com/DevOps_2024_Samuel_Baruffi_bootstrapping_clusters_eks_blueprints) at Conf42 DevOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

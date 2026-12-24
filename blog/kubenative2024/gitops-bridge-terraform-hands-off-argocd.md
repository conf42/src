# For EKS fleets, Git should be the source of truth, not of hope

Conf42 Blog, 2026-12-11. https://www.conf42.com/blog/kubenative2024/gitops-bridge-terraform-hands-off-argocd

In short: Yuriy Bezsonov (AWS) at Conf42 Kube Native 2024 on the GitOps Bridge: Terraform builds EKS clusters, Argo CD runs add-ons and apps across a hub and spokes.

One cluster with one pipeline is fine. Twelve clusters on seven Kubernetes versions with twelve pipelines is how you lose track of what is running where. At Conf42 Kube Native 2024, Yuriy Bezsonov, Senior Solutions Architect at AWS, laid out a pattern for running EKS fleets with GitOps: Terraform creates the clusters and the cloud resources, then hands Kubernetes over to Argo CD through what AWS calls the GitOps Bridge, with a hub cluster managing dev, staging and production spokes.

It is an architecture talk built on EKS Blueprints, so it is AWS-flavoured throughout, but the split of responsibilities between Terraform and Argo CD applies to any cloud.

## Why does the push model break at scale?

Yuriy started where most teams start: Git, an infrastructure-as-code tool such as Terraform, CloudFormation, CDK or Pulumi, a state file in S3, and a pipeline that tests, enforces policy and deploys. Add environments and it stays manageable. Keep growing, across lines of business, legacy apps, stateful workloads and machine learning training and inference, and it does not: too many clusters, versions and pipelines, plus add-ons, team access and per-environment configuration on top.

The push model also has no clear answer to which component holds the truth: Git, the Terraform state, the pipeline or etcd. His verdict: "It is not source of truth anymore, and it's more, I would say, source of hope." Even integrating a new service, his example was Amazon Bedrock, needs someone to wire it into every pipeline, and with many business units it may never happen.

GitOps fixes that with four principles: declarative desired state, stored versioned and immutable in Git, pulled by an agent in the cluster, and continuously reconciled. The payoff is consistency, lower complexity, auditability and better security.

## What is the GitOps Bridge?

The worked example is the AWS Load Balancer Controller. It needs an IAM role and policy that let it manage AWS resources. Installing its Helm chart with Terraform works, but it is push again, and only runs when someone applies.

The bridge splits the job. Terraform creates the IAM role, then writes a Kubernetes secret for the cluster with the role referenced in its annotations. An Argo CD ApplicationSet reads that secret's metadata and generates an Application that installs the add-on with the right configuration. Terraform keeps doing what it is good at, AWS resources and clusters, and Argo CD owns everything inside Kubernetes. The pattern is integrated with EKS Blueprints and works for workloads as well as add-ons, wherever configuration can come from Terraform-generated metadata.

## How does it scale to a fleet?

Generic ApplicationSets live in one add-ons repository and act as templates; Argo CD renders them into different Applications with per-cluster values. In the hub-and-spoke model, a central Argo CD in a hub cluster manages dev, staging and production clusters, each represented by a secret in the hub. Terraform workspaces reuse the same code for each cluster's configuration, and label matching lets different clusters get different add-on versions from the same repository. Argo CD also creates namespaces and enforces RBAC and policies for teams.

Some customers go further and have Argo CD drive AWS Controllers for Kubernetes (ACK) or Crossplane to create the VPC, the EKS cluster, S3 buckets and Amazon RDS databases. At that point, he said, Kubernetes is less a container orchestrator and more a platform framework. Application configuration follows the same layout: one repo with base, staging and prod directories, so production can run different replica counts and secrets from staging.

## How do you keep it secure?

Store Git credentials in AWS Secrets Manager and let the External Secrets Operator create the Argo CD repository secret. Use Kyverno to allow only SSH credentials, and only for approved Git servers. Never let Argo CD reach remote clusters with service account tokens that never expire; configure its application controller, API server and repo server with IAM roles via IRSA or EKS Pod Identity, specify the role when adding a cluster, and have a Kyverno policy reject cluster secrets that carry a kubeconfig token instead of a role.

## Who should watch

Platform teams that have outgrown a pipeline per cluster, and anyone managing Kubernetes add-ons with Terraform's Helm provider and feeling the pain. The talk points to an Argo CD on EKS workshop and the EKS Blueprints GitOps patterns for hands-on follow-up.

## Related Conf42 talks

- Samuel Baruffi on [bootstrapping clusters with EKS Blueprints](https://www.conf42.com/DevOps_2024_Samuel_Baruffi_bootstrapping_clusters_eks_blueprints) at Conf42 DevOps 2024.
- Stephen Levine on [scaling multi-cluster](https://www.conf42.com/Kube_Native_2023_Stephen_Levine_scaling_multi_cluster) at Conf42 Kube Native 2023.
- Roberth Strand on [GitOps with Terraform and Kubernetes](https://www.conf42.com/DevOps_2023_Roberth_Strand_achieve_gitops_terraform_kubernetes) at Conf42 DevOps 2023.

[Watch Yuriy Bezsonov's talk](https://www.conf42.com/Kube_Native_2024_Yuriy_Bezsonov_multicluster_kubernetes_gitops)

[Watch the talk on YouTube](https://youtu.be/IVk7NPUYhMA).

## Watch the talk

[Scaling production grade Kubernetes Multi-Cluster environments using GitOps](https://www.conf42.com/Kube_Native_2024_Yuriy_Bezsonov_multicluster_kubernetes_gitops) at Conf42 Kube Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

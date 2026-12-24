# Karpenter skips the node group and asks EC2 directly

Conf42 Blog, 2026-12-11. https://www.conf42.com/blog/kubenative2024/karpenter-replaces-cluster-autoscaler-node-groups

In short: Chakkree Tipsupa (AWS) at Conf42 Kube Native 2024 on Karpenter v1: right-sized nodes, consolidation, Spot, Graviton and AMI drift upgrades, demoed on EKS.

Cluster Autoscaler scales node groups; Karpenter scales pods' actual needs. At Conf42 Kube Native 2024, Chakkree Tipsupa, Solutions Architect at AWS, explained what changes when you remove the Auto Scaling group from the scaling path on Amazon EKS, then spent most of the talk in a live demo of Karpenter v1: right-sized instances in seconds, a CPU limit that stops the fleet, Spot and Graviton swaps, consolidation, taints and zone spreading.

It is an AWS talk about an AWS-originated project, and a practical one. If you run EKS with Cluster Autoscaler, the demo alone is a good half hour.

## What's wrong with Cluster Autoscaler plus Auto Scaling groups?

Chakkree opened with a party: you do not know how many guests will turn up, so you either reserve too many tables or scramble for more. Fixed capacity on Kubernetes works the same way. He then named three concrete problems.

First, speed. Pending pods trigger Cluster Autoscaler, which talks to the Auto Scaling group, which calls the EC2 API: several hops before a node exists. Second, waste. The node group adds another m5.large for one leftover pod and leaves 1.5 vCPU idle. Third, rigidity. A new deployment that needs GPUs cannot schedule on the existing group, so the platform team has to create a separate GPU node group first.

## How does Karpenter change the path?

Karpenter replaces both Cluster Autoscaler and the Auto Scaling group. It watches pending pods, works out what they need and calls EC2 Fleet itself, picking an instance that fits and, within your constraints, the cheapest one. Node groups as a concept go away.

What you configure instead is a NodePool. The example in the talk allows the c5, m5 and r5 families, excludes nano, micro and small sizes, restricts zones to us-west-2a and us-west-2b, allows both amd64 and arm64 (Graviton), allows Spot and On-Demand (Spot is preferred when both are allowed), and caps the pool at 100 CPUs. You can run a single NodePool for everything, several to isolate expensive hardware, teams, AMIs or noisy tenants, or weighted pools, for example to use Reserved Instances and Savings Plans first before falling back to Spot or On-Demand.

Consolidation handles the waste problem: with the policy set to WhenEmptyOrUnderutilized, Karpenter bin-packs pods onto fewer nodes, or moves two pods sitting on separate m5.xlarge nodes onto one new m5.large. Upgrades ride on drift: an EC2NodeClass that selects the latest AMI alias makes Karpenter roll nodes onto each new EKS-optimised AMI and drain pods as it goes, or you pin a version and bump it when you choose.

## What does the demo show?

The demo starts with two nodes and an inflate deployment that requests one CPU per pod. Scale it to five replicas and a c6a.2xlarge appears; Chakkree's comment was that "it's super fast to detect and this one is faster than auto scaling group and cluster auto scaling". The Karpenter logs show the reasoning: five pods requesting five CPUs, seven pods once kubelet and kube-proxy daemons are counted, and an instance type chosen from the allowed families.

Scale to 20 and twelve pods stay pending, because the NodePool's 10-CPU limit has been reached. Raise it to 1,000 and a c6a.4xlarge arrives for them. Allow arm64 and Spot and Karpenter replaces the On-Demand node with a Graviton Spot instance, which he said can be up to 70% cheaper. Switch consolidation to WhenEmptyOrUnderutilized, scale down, and underutilised nodes are replaced and deleted. A taint on the NodePool keeps pods off new nodes until the deployment gets a matching toleration, and a topology spread constraint makes Karpenter launch nodes across three availability zones.

## What should you know before onboarding?

Install Karpenter from its Helm chart, and do not run the Karpenter controller on nodes it manages, or it can delete the node it is running on. Put it on Fargate or a small dedicated node group. AWS publishes a step-by-step guide to migrating from Cluster Autoscaler, and an existing custom AMI pipeline can be reused.

## Who should watch

EKS operators still on Cluster Autoscaler, and anyone sizing GPU or mixed-architecture workloads who is tired of managing a node group per instance type. As Chakkree warned, Spot only suits workloads that tolerate interruption.

## Related Conf42 talks

- Piyush Mattoo and Dariush Azimi on [Karpenter for Kubernetes optimisation](https://www.conf42.com/Kube_Native_2024_Piyush_Mattoo_Dariush_Azimi_karpenter_kubernetes_optimization) at the same event.
- Raja Ganesan on [cluster autoscaling with Karpenter](https://www.conf42.com/Cloud_Native_2022_Raja_Ganesan_cluster_autoscaling_karpenter) at Conf42 Cloud Native 2022.
- Samuel Baruffi on [EKS clusters with Karpenter](https://www.conf42.com/Cloud_Native_2023_Samuel_Baruffi_aws_eks_cluster_karpenter) at Conf42 Cloud Native 2023.

[Watch Chakkree Tipsupa's talk](https://www.conf42.com/Kube_Native_2024_Chakkree_Tipsupa_karpenter_kubernetes_scaling)

[Watch the talk on YouTube](https://youtu.be/el97ZjbT0m4).

## Watch the talk

[Harness the power of Karpenter to scale, optimize & upgrade Kubernetes](https://www.conf42.com/Kube_Native_2024_Chakkree_Tipsupa_karpenter_kubernetes_scaling) at Conf42 Kube Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

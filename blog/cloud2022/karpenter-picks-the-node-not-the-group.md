# Karpenter skips the node group and picks the instance itself

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/cloud2022/karpenter-picks-the-node-not-the-group

In short: Raja Ganesan (AWS) at Conf42 Cloud Native 2022 on how Karpenter provisions right-sized nodes without node groups, versus Cluster Autoscaler

Cluster Autoscaler assumes every node in a group is a twin. Karpenter does not believe in groups at all. At Conf42 Cloud Native 2022, Raja Ganesan, Cloud Architect at AWS, walked the same scheduling problem through both autoscalers, and the difference is the whole argument: Karpenter reads the pending pods, picks an instance type that fits them, and asks the cloud provider for it directly.

It is a clear, explainer-style talk aimed at people who run Kubernetes nodes and pay for them.

## Why autoscale nodes at all?

Ganesan starts with the honest alternative: some sites simply over-provision. The reasons to do better are resiliency against failures and interruptions, cost (run the cluster at the right size) and predictable availability. He splits Kubernetes autoscaling into two families, scaling pods and scaling the nodes under them, and both Cluster Autoscaler and Karpenter belong to the second.

## The same nine pods, two autoscalers

His example runs on AWS. A cluster has one t3.medium node, and two workloads with four and five replicas are pending, each replica asking for 250 millicores of CPU and 1 GB of memory.

With Cluster Autoscaler, the cluster is a node group of one to ten t3.medium instances. Cluster Autoscaler watches the API server, works out what the Auto Scaling group's launch template offers, and raises the desired count until the pods fit. It ends up adding three more nodes of exactly the same size, because it assumes every node in a group is equivalent. Several matching groups mean it needs expanders to pick one. An unavailable instance type means retries against a preconfigured timeout. Zone balance relies on the provider's own rebalancing, which on AWS can terminate nodes to even things out. And it is happiest when workloads have no zone-specific storage or zone affinity.

With Karpenter there is no node group. It watches for pods marked unschedulable, totals what they need, and calls the EC2 Fleet API directly. In the example it might pick a single m5.xlarge with 4 vCPUs and 16 GB, a different size from the existing t3.medium, which fits all nine replicas at once. When a node is empty, Karpenter removes it.

## What you actually configure

The unit of configuration is a Provisioner, a Karpenter custom resource that uses well-known Kubernetes labels such as zone, instance type and operating system. The API names are the 2022 ones, so check them against the current docs. Nodes go away in three ways: a TTL after which Karpenter drains and deletes the node, an empty-node TTL, or a manual delete.

A few details stand out:

- **Spot first.** With both spot and on-demand allowed, Karpenter prefers spot and falls back to on-demand when spot capacity isn't there. Use it for workloads that tolerate interruption.
- **Upgrades by expiry.** The simplest node upgrade is the expiry TTL: replacement nodes pick up the latest AMI from the launch template.
- **Launch templates.** On AWS, Karpenter creates them for you with the latest EKS-optimised AMI and encrypted EBS volumes. If that is not what you want, bring your own. Bottlerocket is supported the same way.
- **One Provisioner or many.** One is enough for most sites. Separate ones make sense for CPU versus GPU nodes, or per team for cost attribution, but keep them mutually exclusive. If several match a pending pod, Karpenter picks one at random, which is a fun thing to discover during a cost review.
- **Topology spread over affinity.** For availability across zones and capacity types, Karpenter recommends topology spread constraints rather than pod affinity.

## Where the speed comes from

Ganesan's recap names three gains: any instance type the provider offers, not one size per group; no extra orchestration layer such as Auto Scaling groups, so "when there are failures, your retry time is considerably reduced," as Raja Ganesan said at Conf42 Cloud Native 2022; and pods bound to a node as soon as it is launched, so the kubelet can prepare the runtime and pull images while the node is still coming up.

## Who should watch

Platform engineers on EKS weighing Karpenter against Cluster Autoscaler, and anyone who has stared at a node group full of half-empty instances. It is a conceptual walkthrough with a worked example, not a live demo.

## Related Conf42 talks

- Samuel Baruffi on [running an AWS EKS cluster with Karpenter](https://www.conf42.com/Cloud_Native_2023_Samuel_Baruffi_aws_eks_cluster_karpenter) at Conf42 Cloud Native 2023.
- Chris Nesbitt-Smith on [proactive cluster autoscaling in Kubernetes](https://www.conf42.com/Cloud_Native_2023_Chris_NesbittSmith_proactive_cluster_autoscaling_kubernetes) at Conf42 Cloud Native 2023.
- Maish Saidel-Keesing on [AWS container services](https://www.conf42.com/Cloud_Native_2022_Maish_SaidelKeesing_grow_aws_container_services) at the same event.

[Watch Raja Ganesan's talk](https://www.conf42.com/Cloud_Native_2022_Raja_Ganesan_cluster_autoscaling_karpenter)

[Watch the talk on YouTube](https://youtu.be/KrgLiM4rEkk).

## Watch the talk

[Why should you bother about cluster autoscaling using Karpenter](https://www.conf42.com/Cloud_Native_2022_Raja_Ganesan_cluster_autoscaling_karpenter) at Conf42 Cloud Native 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

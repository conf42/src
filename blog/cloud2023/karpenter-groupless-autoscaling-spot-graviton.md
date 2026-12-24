# Karpenter deletes the node group, and that is the whole trick

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/cloud2023/karpenter-groupless-autoscaling-spot-graviton

In short: Yael Grossman (AWS) at Conf42 Cloud Native 2023 on groupless Kubernetes autoscaling with Karpenter, Spot and Graviton

If you have ever maintained twelve Auto Scaling groups so that Cluster Autoscaler can tell a 4xlarge from an 8xlarge, this talk is for you. At Conf42 Cloud Native 2023, Yael Grossman, Specialist Solutions Architect for Flexible Compute at AWS, explains why Karpenter drops node groups entirely and asks EC2 for exactly the instances your pending pods need, and how that makes Spot and Graviton easy to adopt.

## What are we actually optimising?

Grossman defines efficient autoscaling as three related goals plus one constraint. Scale: pay only for what the business needs right now. Density: pick the right instance and bin-pack containers into it. Flexibility: be willing to use whichever of many instance types is cheapest, which is where Spot and Graviton come in. The constraint is operational overhead, because the platform engineer choosing an autoscaler already has a ton of other tasks.

She also decodes the EC2 naming convention on the way: in m6g.xlarge, the family sets the CPU-to-memory ratio, the size sets the CPU count, and the g says Graviton.

## Why is Cluster Autoscaler hard to configure?

The Kubernetes scheduler matches pods to nodes, but it doesn't create nodes. Cluster Autoscaler fills that gap by bridging pods to Auto Scaling groups: a pod goes pending, Cluster Autoscaler picks a group, bumps its desired count, waits for the instance to bootstrap and join, and the pod schedules.

The catch is in how it picks. It simulates how much capacity each group will return, so every group must be homogeneous. "So you need to run each auto scaling group with homogeneous instance types," Yael Grossman said at Conf42 Cloud Native 2023. You can mix c5.2xlarge and c6.2xlarge, but not 2xlarge with 4xlarge. Need small and large nodes, multiple availability zones, On-Demand and Spot? Multiply the groups, and then keep their AMIs and configuration up to date. Her slides show the result: a cluster with a dozen groups across two AZs, and a note that nearly half of AWS Kubernetes customers say configuring cluster autoscaling is challenging. It also fights Spot best practice, which wants you diversified across sizes as well as families.

## How does Karpenter do it differently?

Karpenter watches for unschedulable pods too, but then calls the EC2 Fleet API directly with a request built from those pods' requirements. No pre-built list of instance types, no group in the middle. Scaling decisions happen in seconds even in large clusters, and different applications can share infrastructure.

Configuration is a Kubernetes custom resource, the Provisioner. Left at defaults it can choose from all 600+ EC2 instance types (metal excluded). You can narrow it by attributes, cap the resources a team's workloads may provision, or set a time-to-live after which nodes are replaced. Karpenter reads the usual pod constraints: resource requests, node selectors, affinity, taints and tolerations, topology spread.

Grossman describes three layouts:

- **Single provisioner** for many workloads, mixing Spot and On-Demand or Graviton and x86, maximising sharing.
- **Multiple provisioners** for isolation: GPU nodes you don't want shared because they're expensive, security boundaries, team separation, different AMIs.
- **Prioritised (weighted) provisioners**, for example running 30% of a deployment on Graviton and the rest on x86.

## Why does this make Spot and Graviton easier?

Spot instances can be interrupted with a two-minute notice, so the workload must tolerate moving. Modernised containers usually do: stateless, fault tolerant, bin-packed across sizes and AZs. Karpenter bakes in the Spot playbook: all instance types by default, the price-capacity-optimized allocation strategy that picks the deepest capacity pools, and built-in interruption handling. The discount is up to 90%.

For Graviton, AWS quotes up to 40% better price performance, list prices around 15-20% lower than equivalent x86 instances, and up to 60% better energy efficiency. If you already build multi-architecture images, a provisioner that allows Graviton, Intel and AMD lets Karpenter pick whichever is cheapest, and the container runtime pulls the matching image.

## Who should watch

EKS operators still running Cluster Autoscaler with a pile of node groups, and anyone who wants to try Spot without hand-building the diversification. It is a conceptual talk from AWS, with no live demo; for a hands-on install, the companion Karpenter talk at the same event goes further.

## Related Conf42 talks

- Samuel Baruffi on [just-in-time nodes for EKS with Karpenter](https://www.conf42.com/Cloud_Native_2023_Samuel_Baruffi_aws_eks_cluster_karpenter) at the same event.
- Raja Ganesan on [why cluster autoscaling with Karpenter is worth the bother](https://www.conf42.com/Cloud_Native_2022_Raja_Ganesan_cluster_autoscaling_karpenter) at Conf42 Cloud Native 2022.
- Shelby Spees on [how Honeycomb cut infra spend by 40% with Graviton2](https://www.conf42.com/Cloud_Native_2021_Shelby_Spees_graviton2_honeycomb_infra_spend_highestvolume_service) at Conf42 Cloud Native 2021.

[Watch Yael Grossman's talk](https://www.conf42.com/Cloud_Native_2023_Yael_Grossman_scaling_k8s_clusters_losing_money)

[Watch the talk on YouTube](https://youtu.be/mInIQ8fHhzI).

## Watch the talk

[Scaling K8s Clusters Without Losing Your Mind or Your Money](https://www.conf42.com/Cloud_Native_2023_Yael_Grossman_scaling_k8s_clusters_losing_money) at Conf42 Cloud Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

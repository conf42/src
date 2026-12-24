# Watch Karpenter shrink an EKS cluster you forgot to shrink

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/cloud2023/karpenter-consolidation-eks-demo

In short: Samuel Baruffi (AWS) at Conf42 Cloud Native 2023 on installing Karpenter on EKS and letting consolidation pick cheaper nodes live

Scaling up is the easy half of autoscaling; the money leaks out on the way down. At Conf42 Cloud Native 2023, Samuel Baruffi, Senior Global Solutions Architect at AWS, explains why Cluster Autoscaler struggles on EKS and then spends the second half of the talk in a terminal, installing Karpenter and watching its consolidation feature move pods onto fewer, cheaper nodes without being asked.

## Where does Karpenter sit among the autoscalers?

Baruffi starts from EKS basics: a managed, single-tenant control plane per cluster, data plane nodes in your VPC as self-managed or managed node groups, four supported Kubernetes versions at a time. Then the three Kubernetes autoscalers: HPA adds pods, VPA resizes them, and Cluster Autoscaler adds nodes by bumping an Auto Scaling group when pods go pending.

That works for most workloads, but AWS hears the same three complaints. Node group sprawl, because Cluster Autoscaler can only add more of the same instance type, so GPU jobs, web apps and batch each get their own group, and Spot and On-Demand can't share one managed node group. Slow response for spiky work such as ETL or GPU training, where slow scale-up delays data scientists and slow scale-down wastes expensive accelerators. And the difficulty of balancing utilisation, availability and cost across AZs. His slide puts a number on it: nearly half of AWS Kubernetes customers say configuring cluster autoscaling is challenging.

## What does Karpenter change?

Karpenter replaces Cluster Autoscaler and has no groups. It watches for unschedulable pods, bin-packs them, and calls the EC2 Fleet API for just-in-time capacity that fits their requests and constraints. Going straight to Fleet avoids Auto Scaling group API limits, and Karpenter binds pods to the new node early, so image pulls start before the node reports ready, which shaves seconds off startup. "The goal is to launch 1000 pods within 30 seconds," Samuel Baruffi said at Conf42 Cloud Native 2023.

Configuration is two objects: a Provisioner (what may be launched) and an AWSNodeTemplate (how: subnets, security groups, tags, AMI). His Provisioner examples:

- **Capacity type**: allow Spot and On-Demand together, and Karpenter favours Spot, falling back to On-Demand only when Spot isn't available.
- **Architecture**: arm64 Graviton and amd64 in one provisioner, chosen per pod.
- **Instance shape**: restrict sizes, families, generations and CPUs; restrict AZs.
- **Expensive hardware**: a separate GPU provisioner with a taint, so only pods with the matching toleration land there.

For removal there are two mutually exclusive options. `ttlSecondsAfterEmpty` deletes a node that has run only DaemonSets for N seconds. Consolidation, which he recommends, also replaces underused nodes with cheaper ones. `ttlSecondsUntilExpired` rotates nodes after a set age, a handy way to roll out new AMIs.

## What does the demo show?

The setup is a small managed node group to host Karpenter itself, plus eks-node-viewer, an open source tool that shows each node's instance type and the cluster's cost per hour and month as it changes. Karpenter installs from a Helm chart; Spot interruption handling needs an SQS queue and EventBridge rules created beforehand. It runs as a two-replica Deployment in active/standby, not a DaemonSet (he first tails the standby pod's logs and finds nothing, a mistake everyone makes once).

The first Provisioner is Spot-only, Linux, amd64, 2xlarge and up, C, M and R families, capped at 1,000 CPUs and 8 TB of memory, with a 30-second empty TTL. A pause-container deployment scaled from 0 to 1 to 10 replicas brings up Spot nodes within about a minute, the logs showing each step: found provisionable pods, computed new nodes, discovered the security group and AMI, created a launch template, launched. Scale to zero and the nodes vanish 30 seconds later.

Then he switches to On-Demand with consolidation enabled. Scale to 10 replicas and a second node appears. Scale down to 6 and Karpenter notices everything fits on the bigger node, moves the pods and deletes the smaller one. Scale to 3 and the remaining node sits at 40% utilisation, so Karpenter cordons it, launches a cheaper instance, moves the pods, and only then removes the expensive one.

## Who should watch

EKS operators who want to see Karpenter's behaviour before trusting it with production, especially consolidation. His takeaways: use Spot for stateless workloads spread across nodes and AZs, avoid it for single-pod stateful apps, keep a broad default provisioner plus specific ones for constraints like GPUs, and pair Karpenter with HPA. At the time Karpenter supported only AWS as a provider.

## Related Conf42 talks

- Yael Grossman on [groupless autoscaling with Spot and Graviton](https://www.conf42.com/Cloud_Native_2023_Yael_Grossman_scaling_k8s_clusters_losing_money) at the same event.
- Chris Nesbitt-Smith on [proactive cluster autoscaling](https://www.conf42.com/Cloud_Native_2023_Chris_NesbittSmith_proactive_cluster_autoscaling_kubernetes), also at Conf42 Cloud Native 2023.
- Chakkree Tipsupa on [scaling, optimising and upgrading Kubernetes with Karpenter](https://www.conf42.com/Kube_Native_2024_Chakkree_Tipsupa_karpenter_kubernetes_scaling) at Conf42 Kube Native 2024.

[Watch Samuel Baruffi's talk](https://www.conf42.com/Cloud_Native_2023_Samuel_Baruffi_aws_eks_cluster_karpenter)

[Watch the talk on YouTube](https://youtu.be/TMgpgW2_Ht0).

## Watch the talk

[Just-in-time Nodes for Any AWS EKS Cluster - Auto Scaling with Karpenter](https://www.conf42.com/Cloud_Native_2023_Samuel_Baruffi_aws_eks_cluster_karpenter) at Conf42 Cloud Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

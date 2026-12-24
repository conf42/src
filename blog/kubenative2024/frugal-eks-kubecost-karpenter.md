# The frugal EKS playbook is see the spend with Kubecost, then let Karpenter act

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/kubenative2024/frugal-eks-kubecost-karpenter

In short: Piyush Mattoo and Dariush Azimi (AWS) at Conf42 Kube Native 2024 on cutting Amazon EKS costs with Kubecost visibility and Karpenter autoscaling

The Amazon EKS control plane costs the same whether you run three nodes or three thousand; it is everything else that sneaks up on you. At Conf42 Kube Native 2024, Piyush Mattoo and Dariush Azimi, both Senior Solutions Architects at AWS, take Werner Vogels' Frugal Architect keynote from re:Invent 2023 and apply it to Kubernetes: get granular visibility into where the money goes with Kubecost, then act on it with Karpenter.

It is a conversational, two-person session with two live demos, and the speakers cheerfully admit it is not scripted. That works in its favour: the questions one asks the other are the ones you would ask.

## Where does EKS money actually go?

Piyush starts with the bill. The control plane is fixed at 10 cents an hour, with no extra control plane cost as you scale. The real spend is the data plane: workload cost (pods, containers, autoscaling settings), network cost (data transfer, Elastic Container Registry, load balancers, NAT gateways), and logging and monitoring.

They lean on a CNCF study on Kubernetes costs from December 2023: costs are rising for many organisations, over-provisioning is by far the most common cause, followed by failing to deactivate unused resources and technical debt in workloads not built for cloud native environments. On tooling, the same survey had cloud providers' own tools such as AWS Cost Explorer first and Kubecost first among Kubernetes-specific tools. The pattern they see with customers is both: Cost Explorer for the whole cloud bill, Kubecost hyper-focused on the cluster.

## Kubecost answers who spent it

Dariush demos the Kubecost dashboard, breaking spend down by namespace, pod, controller and any team or environment labels you have set, plus saved reports and a savings page with recommendations such as right-sizing cluster nodes. Kubecost comes in a free and an enterprise tier.

When Dariush is asked what the recommendations are based on, Piyush looks it up live: Kubecost queries metrics from Prometheus (installed by default with it), pulls public AWS pricing through APIs, and can integrate AWS Cost and Usage Reports for account-specific accuracy. Pair it with AWS split cost allocation data, which attributes the cost of a shared EC2 instance, storage and networking to individual workloads based on actual usage, and a node full of pods stops being one opaque line item.

## Karpenter turns the insight into fewer nodes

Cluster Autoscaler adjusts node counts based on pod scheduling, but can be slow and inflexible about instance types, a real limitation when AWS has hundreds of them. Karpenter, built by AWS and donated to the Kubernetes autoscaling special interest group, provisions nodes for unschedulable pods within seconds, picks instance types on the fly, and supports consolidation and bin packing. It is Kubernetes native in the sense that it respects your scheduling constraints: node selectors, affinity, taints and tolerations, topology spread.

The demo uses eks-node-viewer for a live view of nodes, pods and estimated cost per hour and per month. Dariush scales a deliberately named CPU- and memory-hungry app from 7 replicas to 125 and the pods go from pending to running in seconds. Two of the three starting nodes are on-demand and one is spot, because the NodePool allows both capacity types, and a weight parameter favours high-priority workloads.

Piyush explains why Karpenter does not simply grab the cheapest spot instance: the cheapest pool is often tiny and close to interruption, so Karpenter uses the EC2 Fleet API's price-capacity-optimized strategy.

"It gives you the cheapest instance type, but then it doesn't give you the one which is about to be interrupted," Piyush Mattoo said at Conf42 Kube Native 2024.

## Cost optimisation is a habit, not a migration step

The takeaway is visibility plus action. Do not treat cost work as a one-off at migration or cutover; review utilisation continuously, right-size workloads, clean up unused resources and establish cost governance so the savings stick.

## Who should watch

EKS operators who have Cluster Autoscaler running and a bill that keeps growing, and FinOps folks who need to explain where Kubernetes spend lands. It is an intro to both tools, not a deep tuning session.

## Related Conf42 talks

- Chakkree Tipsupa on [Karpenter for Kubernetes scaling](https://www.conf42.com/Kube_Native_2024_Chakkree_Tipsupa_karpenter_kubernetes_scaling), also at Conf42 Kube Native 2024.
- Samuel Baruffi on [Amazon EKS clusters with Karpenter](https://www.conf42.com/Cloud_Native_2023_Samuel_Baruffi_aws_eks_cluster_karpenter) at Conf42 Cloud Native 2023.
- Manoj Kalakoti on [FinOps and cost governance](https://www.conf42.com/Kube_Native_2025_Manoj_Kalakoti_finops_costgovernance_autonomous) at Conf42 Kube Native 2025.

[Watch Piyush Mattoo and Dariush Azimi's talk](https://www.conf42.com/Kube_Native_2024_Piyush_Mattoo_Dariush_Azimi_karpenter_kubernetes_optimization)

[Watch the talk on YouTube](https://youtu.be/YeWxAjUFHQ8).

## Watch the talk

[The Frugal k8s Engineer: Strategies for Amazon EKS](https://www.conf42.com/Kube_Native_2024_Piyush_Mattoo_Dariush_Azimi_karpenter_kubernetes_optimization) at Conf42 Kube Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

# Following one packet through Amazon EKS, hop by hop

Conf42 Blog, 2026-12-05. https://www.conf42.com/blog/cloud2025/life-of-a-packet-amazon-eks-aws

In short: Dumlu Timuralp of AWS at Conf42 Cloud Native 2025 traces pod, Service, NLB and ALB traffic in EKS through routing tables, iptables and the VPC CNI.

When an outage sits between the network team and the platform team, the person who can draw the packet's path wins. At Conf42 Cloud Native 2025, Dumlu Timuralp, a Solutions Architect at AWS with a networking background at Nortel, Brocade and VMware, walked a packet through Amazon EKS from pod to pod, through every Kubernetes Service type, and finally in from the internet via Route 53 and an Application Load Balancer.

This is a proper packet walk: routing tables, ARP entries, MAC rewrites, NAT at each hop. He states the views are his own, observed with public tools, and deliberately shows the least optimal paths to make the mechanics visible.

## The VPC CNI gives pods real VPC addresses

The Kubernetes network model requires every pod to have its own IP and to reach other pods without NAT. Kubernetes leaves the wiring to CNI plugins, and on EKS that is the Amazon VPC CNI. It assigns pod IPs from the VPC CIDR as secondary IPs (or prefixes) on the node's ENIs, adding ENIs as the node fills up, and connects each pod's network namespace to the host with a veth pair.

The detail that makes people squint: inside the pod, eth0 has a /32 address and a default gateway of 169.254.1.1, with a static ARP entry that resolves to the host-side veth's MAC address. That is how all pod traffic ends up in the node's routing stack.

## Secondary ENIs take the long way round

Dumlu's most useful packet walk is about policy-based routing. Traffic arriving for a pod goes through the main routing table to the right veth. Traffic leaving a pod whose IP lives on a secondary ENI matches a separate routing table with one entry: the default gateway out of that ENI. So the reply to a pod on the same subnet still goes via the VPC router. It works, but it is the kind of thing that surprises you during a packet capture at 2am.

## Services: iptables does not care where the pod is

For a ClusterIP Service, kube-proxy watches the API and programs a virtual IP and iptables rules on every node. Traffic to the VIP is destination-NATed to a backing pod picked round robin, and the flow is marked so the reply can be source-NATed back to the VIP. The key point he stresses: iptables does not prefer local pods, so a request can cross nodes even when a matching pod sits right next to the client. He notes kube-proxy can also run on IPVS or eBPF, and that Kubernetes DNS is itself just another ClusterIP Service.

NodePort builds on that with an extra port on every node, and adds source NAT so replies come back the same way. A LoadBalancer Service with an NLB in instance mode registers every node as healthy, including nodes without a backing pod, so traffic can trombone from the NLB to a node and then to another node. In the cloud, he points out, that can mean cross-AZ hops, added latency and data transfer charges.

## Two fixes, in increasing order of directness

The first is `externalTrafficPolicy: Local` on the Service: an extra health check means the NLB only sends traffic to nodes with local pods, and the client IP survives because the node no longer source-NATs. The second is the AWS Load Balancer Controller with target type IP, where pods themselves become load balancer targets and neither NodePort nor iptables is involved. The trade-off he flags is ELB target group quotas for very large Services. For NLB, client IP preservation is a separate attribute.

## Ingress, end to end

The finale stitches it together: Route 53 answers an alias record with the ALB's public IPs, the internet gateway translates the chosen public IP to the ALB's private address in that AZ, and the ALB, which always source-NATs (use X-Forwarded-For for the client IP), forwards to a pod, possibly in another AZ because cross-zone load balancing is on by default. Outbound, the VPC CNI source-NATs pod traffic to the node's primary IP before the internet gateway maps it to a public one.

## Who should watch

Anyone who operates EKS and has ever said "it's the network" without being sure. Network engineers moving into Kubernetes will find the vocabulary maps cleanly onto what they know.

## Related Conf42 talks

- [Federica Ciuffo (AWS) on application networking on Kubernetes](https://www.conf42.com/Cloud_Native_2023_Federica_Ciuffo_application_networking_kubernetes) at Conf42 Cloud Native 2023.
- [Pranshu Srivastava (Cloudera) on Cilium and eBPF](https://www.conf42.com/Golang_2025_Pranshu_Srivastava_cilium_ebpf_networking) at Conf42 Golang 2025, the kube-proxy alternative Dumlu mentions.
- [Samuel Baruffi (AWS) on just-in-time EKS nodes with Karpenter](https://www.conf42.com/Cloud_Native_2023_Samuel_Baruffi_aws_eks_cluster_karpenter) at Conf42 Cloud Native 2023.

[Watch Dumlu Timuralp's talk](https://www.conf42.com/Cloud_Native_2025_Dumlu_Timuralp_networking_performance_optimization), part of [Conf42 Cloud Native 2025](https://www.conf42.com/cloud2025).

[Watch the talk on YouTube](https://youtu.be/LZahLhuuxSQ).

## Watch the talk

[Life of a packet in Amazon EKS](https://www.conf42.com/Cloud_Native_2025_Dumlu_Timuralp_networking_performance_optimization) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

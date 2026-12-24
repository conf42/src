# Follow one packet from pod to pod and Kubernetes networking clicks

Conf42 Blog, 2026-12-08. https://www.conf42.com/blog/devsecops2024/follow-a-packet-between-kubernetes-pods

In short: Abdul Karim Memon (ReLambda) at Conf42 DevSecOps 2024 on pod IPs, CNI plugins, veth pairs, overlay networks and how services use iptables NAT

Kubernetes doesn't hand out pod IPs. Something else does, and most people running clusters couldn't name it. At Conf42 DevSecOps 2024, Abdul Karim Memon, co-founder of ReLambda with more than a decade in DevOps and SRE, traces a single packet from one pod to another: on the same node, across nodes, through an overlay network and finally through a Service, where iptables quietly rewrites the destination.

It's a 101 and says so in the title. If you've ever nodded along to the word CNI without being sure what it does, this is the talk that fills the gap.

## Why does every pod get its own IP?

Pods are the smallest deployable unit: one or more containers sharing a network and storage namespace, so they talk over localhost. They're atomic (if something breaks, the whole pod is replaced) and ephemeral, so a pod's IP is never permanent.

Kubernetes uses an IP-per-pod model: every pod gets a unique address, and pods reach each other directly, without NAT inside the cluster. Abdul's example makes the payoff concrete. On one VM, a Python app in pod A and a Java app in pod C both listen on port 3000 with no conflict, something you can't do with two processes on a plain VM. Inside pod C, a Datadog agent scrapes the Java app at `localhost:3000/metrics` because the two containers share the namespace.

## Who actually assigns the IP?

Not Kubernetes. As Abdul said at Conf42 DevSecOps 2024, "Kubernetes doesn't itself get involved in the IP address management". His walk through pod creation:

1. The scheduler places the pod on a node.
2. The kubelet tells the container runtime (containerd in his example) to create it.
3. containerd creates a sandbox and the pod's network namespace.
4. It hands networking to a CNI plugin, which works with your networking solution (Flannel, Calico, the AWS VPC CNI) to assign an IP from the pool.
5. A pause container is created to hold the network setup.
6. The application containers start, sharing the pause container's IP.

Delegating to CNI is what lets Kubernetes support so many networking options. On Amazon EKS, he notes, the VPC CNI add-on is the only officially supported plugin; Calico or Cilium will run but aren't supported.

## How does a packet cross the node?

Each pod's namespace is isolated, so traffic goes through the node's root namespace. Pods connect to it through virtual Ethernet (veth) pairs, which Abdul describes as pipes, and his reminder of why they come in twos: "A pipe cannot have one end." On the same node, the packet leaves pod A's `eth0`, goes through its veth pair to the bridge (`cbr0`), which acts as a virtual switch, recognises the destination veth and delivers it to pod B, with source and destination untouched.

Across nodes, the bridge sees the destination isn't local and sends the packet out of the host. Getting it to the right node among possibly hundreds is the CNI plugin's job. On node 2 the bridge forwards it to the right veth pair, and pod C receives it.

## When do you need an overlay network?

When the pod IP range runs out, when you need traffic isolated for security or multi-tenancy, or when the physical network can't route pod-to-pod traffic. Flannel is his example. A `flannel0` device in each node's root namespace intercepts packets the bridge can't deliver locally, looks up which node hosts the destination pod in its mapping, and wraps the original packet in a new one addressed node to node. On arrival, the flannel device on node 2 unwraps it and it continues to pod C as usual. Weave, Calico and Cilium are named as other CNI plugins that support overlays.

## What do Services do to the packet?

Pod IPs change, so Services give a stable name and IP in front of a set of pods, picked by label selector and resolved by DNS. The interesting part is underneath. A packet addressed to a Service IP doesn't match anything on the bridge and heads for the default gateway, but iptables intercepts it first and performs DNAT, rewriting the destination to one of the backend pods. Conntrack remembers the connection, so on the way back iptables applies SNAT, rewriting the source so pod A believes it heard from the Service. That's load balancing without the client ever knowing the pod IPs.

## Who should watch

Developers and DevOps engineers who use Kubernetes daily but treat its network as a black box, and anyone about to debug their first pod-cannot-reach-service ticket. People who already know their CNI's datapath, or who run eBPF-based networking that replaces iptables, will find it basic.

## Related Conf42 talks

- Federica Ciuffo on [application networking in Kubernetes](https://www.conf42.com/Cloud_Native_2023_Federica_Ciuffo_application_networking_kubernetes) at Conf42 Cloud Native 2023.
- Pranshu Srivastava on [Cilium and eBPF networking](https://www.conf42.com/Golang_2025_Pranshu_Srivastava_cilium_ebpf_networking) at Conf42 Golang 2025.
- Shahar Azulay on [Kubernetes observability with eBPF](https://www.conf42.com/Cloud_Native_2023_Shahar_Azulay_kubernetes_observability_ebpf) at Conf42 Cloud Native 2023.

[Watch Abdul Karim Memon's talk](https://www.conf42.com/DevSecOps_2024_Abdul_Karim_Memon_kubernetes_networking)

[Watch the talk on YouTube](https://youtu.be/fNVAyIw5ohw).

## Watch the talk

[Kubernetes Networking 101](https://www.conf42.com/DevSecOps_2024_Abdul_Karim_Memon_kubernetes_networking) at Conf42 DevSecOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

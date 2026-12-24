# A placeholder pod turned a four-minute scale-up into seven seconds

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/cloud2023/placeholder-pods-proactive-autoscaling

In short: Chris Nesbitt-Smith (UK Government) at Conf42 Cloud Native 2023 on keeping a spare Kubernetes node warm with low-priority placeholder pods

Cluster Autoscaler only adds a node once a pod is already pending, so every scale-up starts with a wait. At Conf42 Cloud Native 2023, Chris Nesbitt-Smith, a consultant to UK government who has run Kubernetes in production since version 0.4, shows a cheap hack around that: a big, low-priority placeholder pod that holds a spare node and gets evicted the moment real work needs the room. In his live demo, the second node's pod went from about three to four minutes to 7 seconds.

## Where do the minutes go?

Nesbitt-Smith starts from scheduler basics and one rule he would settle for if you remember nothing else: set requests and limits on every container. "So if you don't specify requests and limits, Kubernetes will play completely blind," Chris Nesbitt-Smith said at Conf42 Cloud Native 2023. Nodes get oversubscribed and you end up firefighting.

With requests set, Kubernetes looks like a reasonably skilled Tetris player, fitting app blocks onto node boards. The catch is that the board is smaller than the box says. An 8 GB, 2 CPU node won't fit four 1.5 GB pods, because memory and CPU are reserved for the operating system, the kubelet and the eviction threshold. His AWS example: about 255 MB for the kubelet plus 11 MB per pod the instance can run, 100 MB for the OS and another 100 MB for eviction. The fourth pod goes pending and a new node is ordered.

Then the timeline, starting from a traffic spike: roughly 90 seconds for the HPA to decide to add pods, about 30 seconds for Cluster Autoscaler to request a node, three to four minutes for the machine to boot, another 30 seconds to join the cluster, and then an image pull onto a cold node.

## Is failing a few requests really that bad?

To make the trade-off tangible, he built a fake Kubernetes scheduler library that simulates days of scaling in milliseconds, and a game on top of it called Black Friday: you are the SRE team for a retailer with a three-tier app facing spikes on Black Friday and Cyber Monday. In his run, under-provisioning cost $1,154 in SLA penalties while the company still came out about $15,000 ahead of having no autoscaling at all. The point is that just enough infrastructure, not maximum safety, wins the game.

His other way to stack the odds is not to scale at all: size nodes so the workload fits, using an instance calculator his team built to compare how efficiently different instance types pack a given pod shape, with or without DaemonSets and agents.

## How does the placeholder trick work?

Run a placeholder pod sized to fill a whole node, so nothing real can share it, with a PriorityClass of -1. Every other pod, even ones with default priority, outranks it. When real pods need space, the scheduler evicts the placeholder, the real pods start right away on the warm node, and the now-pending placeholder makes Cluster Autoscaler order the next node. You are always one node ahead.

The live demo on Linode is honest about live demos: one cluster's timer never loaded and he fell back to a second cluster. Without the placeholder, scaling from one replica to five filled the first node within seconds and left the fifth pod waiting about three minutes. With the placeholder, the fifth pod was running in 7 seconds.

A recorded HPA run tells the same story under load. Without the placeholder, served requests per second flatten for roughly four minutes while nodes boot. With it, the curve keeps climbing. Traffic sometimes outpaces even the spare node, so new nodes fill before a placeholder can land, but there is always a node request in flight and no requests fail.

## What does it cost?

A node doing nothing but holding a placeholder is money spent on purpose, the same logic as a hot spare in a RAID array. His suggestion for getting value back: replace the placeholder with real low-priority work that can stop and start, such as housekeeping, analytics or machine learning jobs, or less critical services, so the shopping cart preempts the internal tools. Asked about oversubscribing VMs underneath Kubernetes, his answer is short: you are in for a bad day.

## Who should watch

Anyone whose HPA reacts fine but whose users still wait minutes during spikes, and teams sizing node pools for the first time. It works with any cloud's Cluster Autoscaler; no extra tooling needed.

## Related Conf42 talks

- Samuel Baruffi on [just-in-time nodes for EKS with Karpenter](https://www.conf42.com/Cloud_Native_2023_Samuel_Baruffi_aws_eks_cluster_karpenter) at the same event.
- Yael Grossman on [scaling Kubernetes clusters without losing your mind or your money](https://www.conf42.com/Cloud_Native_2023_Yael_Grossman_scaling_k8s_clusters_losing_money), also at Conf42 Cloud Native 2023.
- Rob Richardson on [horizontal autoscaling with Kubernetes](https://www.conf42.com/Kube_Native_2022_Rob_Richardson_horizontal_autoscaling) at Conf42 Kube Native 2022.

[Watch Chris Nesbitt-Smith's talk](https://www.conf42.com/Cloud_Native_2023_Chris_NesbittSmith_proactive_cluster_autoscaling_kubernetes)

[Watch the talk on YouTube](https://youtu.be/sVLGhZWDZ-k).

## Watch the talk

[Proactive cluster autoscaling in Kubernetes](https://www.conf42.com/Cloud_Native_2023_Chris_NesbittSmith_proactive_cluster_autoscaling_kubernetes) at Conf42 Cloud Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

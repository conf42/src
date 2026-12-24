# A placeholder pod turns a four-minute node wait into seven seconds

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/devsecops2022/placeholder-pods-cut-node-wait-to-seconds

In short: Chris Nesbitt-Smith (UK Government) at Conf42 DevSecOps 2022 on why Kubernetes node scaling takes minutes and how low-priority placeholder pods pre-scale

The Kubernetes cluster autoscaler only adds a node once a pod is already stuck pending, and by then your users have been waiting for minutes. At Conf42 DevSecOps 2022, Chris Nesbitt-Smith, a consultant to UK Government who has run Kubernetes in production since version 0.4, explains where those minutes go and shows a pattern that keeps a spare node warm: a big, low-priority placeholder pod. In his live demo, scaling onto a new node went from close to four minutes to about seven seconds.

It's a fun, demo-heavy talk, complete with a Black Friday game and a candid running commentary on the demo gods.

## Why does the scheduler need requests and limits?

The scheduler doesn't know how much CPU and memory a pod uses; you have to tell it. Without requests and limits, he warns, Kubernetes plays blind, nodes get oversubscribed and you spend your days firefighting. If that's the only thing you take away, he says, the talk was worth it. Requests are the initial ask; limits are where CPU gets throttled and memory overruns get the container killed. With them, Kubernetes turns out to be a reasonably skilled Tetris player.

The catch is that a node's spec sheet is not what your pods get. Memory and CPU are reserved for the operating system, the kubelet and the eviction threshold. His example: on an 8 GB, two-CPU node you might expect four pods of 1.5 GB and a quarter CPU to fit, but one stays pending and triggers a new node.

## Where do the minutes go?

He adds up the scale-out path. About 90 seconds for the horizontal pod autoscaler to react, around 30 seconds for the cluster autoscaler to ask the cloud for a node, three to four minutes for the machine to boot, another 30 seconds to join the cluster, plus pulling your image onto a machine with an empty cache.

To make that cost tangible he built a fake Kubernetes scheduler library (appvia's cloud-spend-forecaster) that simulates days of scaling in tens of milliseconds, and a game on top of it called Black Friday. You run SRE for a retailer with a three-tier app facing Black Friday and Cyber Monday spikes, and tune node counts and scaling thresholds. His run failed some requests and paid $1,154 in SLA penalties, yet ended about $15,000 ahead of having no autoscaling at all. Just enough infrastructure, not perfect infrastructure, is the goal.

## Option one: don't scale

It sounds flippant, but a correctly sized node might hold your whole workload. With so many instance types on offer, he demos the Learnk8s Kubernetes instance calculator, which shows how efficiently pods of a given shape pack onto instance types across AWS, GCP and Azure, accounting for reserved resources and DaemonSets.

## Option two: scale before you need to

The placeholder pattern: deploy a pod sized to fill a whole node, give it a priority class of minus one, and let it sit there. When real workload arrives, the scheduler evicts the placeholder to make room, the placeholder goes pending, and the cluster autoscaler boots a fresh node for it. As Nesbitt-Smith said at Conf42 DevSecOps 2022, this keeps you "always one step ahead."

On a real Linode cluster, scaling a deployment from one to five replicas took about three to four minutes without the placeholder, because the fifth pod had to wait for a node. With it, the pod landed on the spare node in about seven seconds. A recorded HPA demo under ramping traffic tells the same story: without the placeholder, served requests per second flatten for the four minutes of node boot; with it, traffic climbs steadily with no failed requests, even when the HPA outpaces the node provisioning.

## What does the spare node cost?

Money, obviously, and he says so when asked: it's a hot spare, like the spare drive in a RAID array, except you're saving minutes rather than a trip to the data centre. His better answer is to make the spare capacity useful. Instead of an idle placeholder, run low-priority work that tolerates being stopped (housekeeping, analytics, machine learning, less important services) and let priorities express what the business cares about, such as the shopping cart over the service desk.

And a short answer to a question about oversubscribing VMs in VMware under Kubernetes: you're in for a bad day. Kubernetes needs real resources and the most accurate information you can give it.

## Who should watch

Anyone running bursty workloads on the cluster autoscaler, and teams arguing about cost versus latency during scale-out. Karpenter users will still find the timing breakdown and the priority trick useful.

## Related Conf42 talks

- Raja Ganesan on [cluster autoscaling with Karpenter](https://www.conf42.com/Cloud_Native_2022_Raja_Ganesan_cluster_autoscaling_karpenter) at Conf42 Cloud Native 2022.
- Rob Richardson on [horizontal autoscaling](https://www.conf42.com/Kube_Native_2022_Rob_Richardson_horizontal_autoscaling) at Conf42 Kube Native 2022.
- Joshua Fox on [Kubernetes autoscaling and reliability](https://www.conf42.com/Observability_2026_Joshua_Fox_kubernetes_autoscaling_reliability) at Conf42 Observability 2026.

[Watch Chris Nesbitt-Smith's talk](https://www.conf42.com/DevSecOps_2022_Chris_NesbittSmith_proactive_cluster_autoscaling_kubernetes)

[Watch the talk on YouTube](https://youtu.be/AF2FjGTBRUQ).

## Watch the talk

[Proactive cluster autoscaling in Kubernetes](https://www.conf42.com/DevSecOps_2022_Chris_NesbittSmith_proactive_cluster_autoscaling_kubernetes) at Conf42 DevSecOps 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

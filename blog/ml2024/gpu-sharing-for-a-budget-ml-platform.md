# An ML platform on three PCs comes down to GPU sharing

Conf42 Blog, 2026-12-13. https://www.conf42.com/blog/ml2024/gpu-sharing-for-a-budget-ml-platform

In short: Zhiya Zang (TikTok) at Conf42 Machine Learning 2024 on building an affordable ML platform where GPU sharing, not more hardware, does the heavy lifting

Most ML platform talks assume a rack of A100s and a budget line to match. Zhiya Zang, Senior Software Engineer at TikTok, went the other way at Conf42 Machine Learning 2024: what does a usable ML platform look like when you have one PC, or three, and a handful of consumer GPUs? His answer fits in one sentence. Zhiya Zang said at Conf42 Machine Learning 2024: "So the key point of affordability is GPU sharing."

The proof at the end is a platform he built a few years earlier that ran on three PCs with three 1060-class cards.

## Why is an idle GPU the real cost problem?

He lists four ways a GPU wastes money. It is expensive to begin with. It sits idle outside working hours. It is also idle during working hours, because most workloads spend time on CPU and IO between kernel launches, so a model that runs "solely on the GPU" rarely hits 100% utilisation. And GPUs keep getting more powerful while experiments often use small hyperparameters and a fraction of the memory. One job per card leaves most of the card unused.

The audience he has in mind is the one priced out of the usual platform: startups and small businesses that need to scale later rather than buy now, universities and labs teaching end-to-end ML on a single machine, non-profits, and freelancers working on one PC with one GPU.

## What can you leave out?

He splits a typical platform into an application layer, infrastructure and hardware. The application layer has an ML side (data engineering, experiments, training, inference) and a data side (feature store, model management, data lake). His affordable version drops the data side entirely for now. The target users handle small datasets, and because the data platform and the ML platform can be decoupled, a dedicated data platform can be built separately once the business grows. A useful bit of discipline: the cheapest component is the one you postpone.

## How do you run Kubernetes on one PC?

The platform needs separate container environments for experiments, training and inference, which means Kubernetes. He notes Kubernetes wants at least three nodes, and the hardware may be a single box. His fix is OpenStack underneath: it has a single-machine deployment path, handles a mix of VMs, containers and bare metal, scales from one machine to a multi-node cluster, and can later be removed when the platform moves to a self-hosted or public cloud, without disrupting the Kubernetes cluster above it. OpenStack as a stepping stone rather than a destination is not a common take, and it is the most reusable idea in the talk.

## Which GPU sharing option fits which job?

This is the core of the talk, a tour of four options:

- **NVIDIA Multi-Instance GPU (MIG)**: partitions a card into up to seven isolated instances with dedicated compute, memory and bandwidth. The strongest isolation, good for inference and small training jobs, and ruled out here because only high-end professional GPUs support it; the cheapest he points to is the A30.
- **GPU time-slicing**: each process gets the whole GPU for a time slice. Flexible, but no memory or fault isolation. One process hogging VRAM or crashing hurts everyone else, and the context switching stretches total task time, so he places it with training rather than latency-sensitive inference.
- **NVIDIA MPS**: merges processes into one shared GPU context and one command queue, which cuts context-switching overhead and works on all current GPUs. The catch: if one task fails, all tasks sharing the context fail, so he keeps it for experiments.
- **Tencent TKE GaiaGPU**: an open-source, third-party approach based on CUDA hijacking. It intercepts CUDA memory allocation and release calls to enforce per-container memory limits, and monitors utilisation to cap compute with hard or soft limits. Because the compute limit is enforced by monitoring and adjusting, it guarantees fairness over the long run, not over short bursts, so very short tasks such as inference are a poor fit.

The mapping is the takeaway: MIG for isolation if you can afford the card, time-slicing for training, MPS for experiments, GaiaGPU when you need isolation on consumer hardware.

## Who should watch

Anyone running ML on a teaching lab machine, a startup's spare workstations or a single home GPU, and platform engineers who want a compact comparison of GPU sharing modes. It is an architecture overview, not a step-by-step build, and the GaiaGPU section rewards a follow-up read of the 2018 paper he cites.

## Related Conf42 talks

- Mofizur Rahman on an [end-to-end ML platform on Kubernetes](https://www.conf42.com/Machine_Learning_2021_Mofizur_Rahman_E2E_ML_Platform_Kubernetes) at Conf42 Machine Learning 2021.
- Piotr Zaniewski on [sandboxes and multi-tenant GPUs](https://www.conf42.com/Kube_Native_2025_Piotr_Zaniewski_sandboxes_gpu_multitenant) at Conf42 Kube Native 2025.
- Andrei Novoselov on [managing Kubernetes on OpenStack with Magnum and Cluster API](https://www.conf42.com/Cloud_Native_2023_Andrei_Novoselov_managing_k8s_openstack_magnum_cluster_api) at Conf42 Cloud Native 2023.

[Watch Zhiya Zang's talk](https://www.conf42.com/Machine_Learning_2024_Zhiya_Zang_affordable_platform)

[Watch the talk on YouTube](https://youtu.be/-d0ekeOv7sU).

## Watch the talk

[Affordable ML Platform](https://www.conf42.com/Machine_Learning_2024_Zhiya_Zang_affordable_platform) at Conf42 Machine Learning 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

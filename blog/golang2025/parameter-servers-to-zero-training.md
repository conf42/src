# From parameter servers to ZeRO, how distributed training got unstuck

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/golang2025/parameter-servers-to-zero-training

In short: Aditya Singh of UW-Madison at Conf42 Golang 2025 traces distributed deep learning from parameter servers through Ring-AllReduce and pipelines to ZeRO.

Every big jump in model size over the past decade needed a systems trick to go with it. At Conf42 Golang 2025, Aditya Singh, a computer science master's student at UW-Madison, gave a compact history of those tricks, from the parameter server to Ring-AllReduce, pipeline parallelism and ZeRO, with each step framed as a fix for the bottleneck the previous one created.

It is a short, conceptual talk with good analogies and no code, and it has nothing to do with Go. As a primer on why your training framework has the knobs it has, it works well.

## The parameter server, and the stadium with one exit

Early distributed training used data parallelism: each device takes a batch and syncs with the others. The parameter server put a central node in charge of the model, with workers sending gradients to it. Synchronous mode was simple but slow; asynchronous mode was faster but optimized less well and introduced inconsistencies.

The flaw was the centre. Aditya compares it to a stadium emptying through one door: with dozens or hundreds of workers the server overloads, and it is a single point of failure on top. He groups the resulting pain into three problems that recur through the rest of the talk: communication overhead from syncing huge tensors, stragglers holding back synchronous rounds, and expensive GPUs sitting idle while they wait.

## Ring-AllReduce replaces the junction with a roundabout

The next step removes the server. GPUs sit in a ring, each talks only to its neighbours, and gradients are summed as they travel around. Every node does equal work, network congestion falls and scaling becomes close to linear, up to a point. His traffic analogy, a roundabout instead of one jammed intersection, is the one that sticks.

## When the model will not fit: pipelines and ZeRO

Faster syncing does not help when one model is too big for one device. Pipeline parallelism splits the layers across GPUs, so one handles the first block of layers, the next handles the following block, and micro-batches keep each stage of the assembly line busy during forward and backward passes.

ZeRO attacks a different waste: in plain data parallelism, every GPU holds a full copy of the parameters, gradients and optimizer state. ZeRO shards those across devices and fetches what it needs when it needs it. Aditya's analogy is a class splitting the textbooks so each student carries one book, rather than everyone carrying the full set. He credits it with roughly eight times better memory efficiency, which is what makes trillion-parameter training practical.

## Big batches and less chatter

Two more pieces round it out. Large batches improve throughput but can hurt convergence, so layer-wise optimizers LARS and LAMB adapt learning rates per layer, with LAMB aimed at transformer-style models; together they make batch sizes above 32,000 workable without weeks of tuning. Communication gets cheaper through gradient compression, which drops or delays tiny values, and quantization, which sends fewer bits per number, like JPEG for gradients.

The talk closes with a comparison of training time and memory efficiency for the same model across each milestone, showing each step cutting the time and raising efficiency.

## Who should watch

Engineers moving from serving models to training them, platform teams buying GPU capacity who want to understand what the ML team is asking for, and anyone who has seen ZeRO stages in a config file and wondered what they mean. Practitioners who already tune DeepSpeed or FSDP will find it a refresher.

## Related talks

- [Amol Lele on real-time ML training profiling in Go](https://www.conf42.com/Golang_2026_Amol_Lele_real_time_training) at Conf42 Golang 2026.
- [Piotr Zaniewski on multi-tenant GPU sharing with vCluster](https://www.conf42.com/Kube_Native_2025_Piotr_Zaniewski_sandboxes_gpu_multitenant) at Conf42 Kube Native 2025.

[Watch Aditya Singh's talk](https://www.conf42.com/Golang_2025_Aditya_Singh_deep_learning_systems), part of [Conf42 Golang 2025](https://www.conf42.com/golang2025).

[Watch the talk on YouTube](https://youtu.be/xmhfoVd3pww).

## Watch the talk

[Evolving Architectures in Distributed Deep Learning: From Parameter Servers to ZeRO Systems](https://www.conf42.com/Golang_2025_Aditya_Singh_deep_learning_systems) at Conf42 Golang 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

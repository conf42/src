# Your GPU cluster is waiting on the network, not the GPUs

Conf42 Blog, 2026-12-01. https://www.conf42.com/blog/sre2025/gpu-clusters-wait-on-the-network

In short: Murali Krishna Reddy Mandalapu of Renesas at Conf42 SRE 2025 on interconnect bottlenecks in GPU HPC clusters, RDMA, topologies and adaptive routing.

GPU compute has been growing much faster than the links between GPUs, and at scale the network becomes the computer's bottleneck. At Conf42 Site Reliability Engineering 2025, Murali Krishna Reddy Mandalapu, Senior Director of Hardware Engineering at Renesas Electronics, laid out why interconnects throttle GPU-accelerated HPC clusters and which topologies, protocols and software tricks claw the performance back.

His headline framing: compute capacity outpaces interconnect bandwidth improvements by three to four times per hardware generation, and in modern HPC applications interconnect latency and congestion can eat 30 to 50% of total execution time, even in well-optimised workloads. You bought thousands of GPUs; a third of the time, some of them are waiting for a packet.

## Three ways the fabric fails you

Murali names three limits of traditional interconnects:

- **Bandwidth saturation.** GPUs produce data faster than the network drains it, buffers congest and compute pipelines stall.
- **Routing inefficiency.** Static routing cannot react to congestion, so traffic keeps taking the bad path during heavy workloads.
- **Synchronisation overhead.** Collective operations need barriers, and tiny latency variations compound as node counts reach the thousands.

The last one is the one that surprises people coming from web systems. In a collective, the slowest participant sets the pace for everyone.

## Pick the topology for your traffic pattern

The topology tour is a good refresher. Fat-tree gives non-blocking communication with full bisection bandwidth and predictable latency, at the cost of switch counts that grow steeply. A 3D torus wraps a mesh around itself for low hop counts and simpler wiring, well suited to nearest-neighbour patterns common in physics simulations. Dragonfly uses hierarchical groups of high-radix routers to shrink network diameter and cable length, trading local and global bandwidth more cheaply.

There is no winner, and that is the point: the right topology depends on what your application actually sends.

## Take the CPU out of the path

RDMA moves data memory to memory across the fabric without the CPU in the middle. Murali cites up to 55% lower end-to-end latency and 97% protocol efficiency for medium-sized messages.

Two case studies make it concrete. Frontier gained 24.8% from dynamic adaptive routing over static routing, using the Slingshot interconnect's congestion control on a dragonfly topology. NVIDIA's Selene pairs 200 Gb/s InfiniBand HDR with full bisection bandwidth, RDMA, and NCCL collectives tuned to the topology.

## Software still matters

On the software side he lists adaptive routing that reconfigures paths from live traffic, topology-aware algorithms that map communication onto physical layout to cut cross-switch traffic, NCCL tuning to eliminate redundant transfers, and load balancing across multiple paths.

The benchmark table is a handy mental model: traditional Ethernet at 12.5 GB/s and 10 microseconds, InfiniBand HDR at 25 GB/s and 3.5 microseconds, NVLink at 50 GB/s and 1.8 microseconds, with photonic interconnects projected at 100 GB/s and 0.5 microseconds. He closes on what is coming next: dedicated network processing units, silicon photonics and network interfaces co-packaged with the GPU.

## Who should watch

Infrastructure engineers and SREs who now run GPU clusters for training or simulation and have mostly worked with request-response systems. It is a hardware-leaning survey, not a tuning guide, but it gives you the vocabulary to ask why your scaling curve flattened at 64 nodes. His practical advice: profile your communication patterns before buying anything.

## Related Conf42 talks

- [Nishant Modak on mapping GPU metrics to the workload that owns them](https://www.conf42.com/MLOps_2026_Nishant_Modak_gpu_workload_metric) at Conf42 MLOps 2026, the observability side of GPU fleets.
- [Sai Prasad Mukala on GPU-accelerated AI at the edge](https://www.conf42.com/Machine_Learning_2025_Sai_Prasad_Mukala_intelligence_edge_gpu) at Conf42 Machine Learning 2025, for GPUs far from the data centre fabric.

[Watch Murali Krishna Reddy Mandalapu's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Murali_Krishna_Reddy_Mandalapu_overcoming_interconnect_bottlen), part of [Conf42 SRE 2025](https://www.conf42.com/sre2025).

[Watch the talk on YouTube](https://youtu.be/32JsOcwb-mY).

## Watch the talk

[Overcoming Interconnect Bottlenecks in GPU-Accelerated HPC Clusters for Scalable Exascale Performance](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Murali_Krishna_Reddy_Mandalapu_overcoming_interconnect_bottlen) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

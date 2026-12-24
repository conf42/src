# What HPC hardware teaches cloud infrastructure about watts

Conf42 Blog, 2026-12-07. https://www.conf42.com/blog/devops2025/hpc-hardware-lessons-for-cloud-infrastructure

In short: FNU Parshant of Arm at Conf42 DevOps 2025 tours HPC interconnects, low-power SoCs and chiplets, and why the cloud inherits them.

Most DevOps talks start at the YAML. FNU Parshant, a staff RTL design engineer at Arm with 12 years in VLSI design, starts at the silicon. At Conf42 DevOps 2025 he walks through how high-performance computing got faster without melting the power budget (faster interconnects, low-power system-on-chip designs, 3D stacking and chiplets) and why those same ideas end up in the cloud instances your pipelines run on.

Honest scope first: this is a hardware survey, not a hands-on infrastructure talk. There is no Terraform here. What you get is a chip designer's map of where performance per watt actually comes from, which is useful context the next time someone asks why the Graviton bill looks different.

## The network between the chips is the computer

Parshant opens with interconnects, and he frames them as the backbone of an HPC system. The older generation he describes topped out around 100 Gbps; today's run at up to 400 Gbps with sub-microsecond latency. His point is less the headline speed and more what it enables: workloads that used to stall on data transfer, like localised weather simulation or training a large model, become feasible because nodes stop waiting on each other.

If you have ever profiled a distributed job and found it spending its life in all-reduce, this section will feel familiar. The fix at this scale is physical, not a config flag.

## Power is the constraint that shapes everything

The middle of the talk is about low-power SoC design. Parshant cites up to 75% power savings for modern designs over traditional architectures, and names concrete examples: AWS Graviton as a custom SoC in the cloud, NVIDIA SoC-based GPUs in autonomous driving, AMD EPYC consolidating compute and memory bandwidth. The thread tying them together is integration. CPUs, GPUs and FPGAs on one chip means fewer hops, less wasted energy and a smaller server footprint.

He then gets into packaging: 3D stacking (high-bandwidth memory on NVIDIA GPUs is the example) and chiplets (AMD Ryzen). Stacking shortens interconnect distances; chiplets improve yield and let vendors scale core counts without betting the wafer on one giant die.

## The next bottlenecks are heat and software

The closing section lists what still hurts. Thermal management comes first: dense chips run hot, and he points to liquid immersion cooling as one answer data centres are adopting. Interconnect scaling past one terabit per second is next, with silicon photonics as the candidate. Third, and most relevant for software people, is the tooling needed to actually use heterogeneous hardware: he names NVIDIA CUDA and AMD ROCm as the frameworks that decide whether all that silicon gets used or sits idle.

That last point is the bridge to DevOps. Hardware keeps getting more specialised, and the teams that schedule work onto it well get the efficiency the spec sheet promised.

## Who should watch

Platform and infrastructure engineers who pick instance types, run GPU fleets or care about the energy line on the cloud invoice will get the most out of it. If you want a deployment walkthrough, skip it; if you want to know what is under the hypervisor, it is a compact tour. Frontier and Fugaku, the exascale and Arm-based supercomputers, make cameo appearances.

## Related Conf42 talks

- Parshant returned with [Securing Tomorrow's Hardware: Dual-State Models in the AI Era](https://www.conf42.com/Cloud_Native_2025_FNU_Parshant_securing_hardware) at Conf42 Cloud Native 2025, this time on hardware security.
- [Machine Learning Innovations in Hardware Verification for High-Speed Protocol Testing](https://www.conf42.com/Machine_Learning_2025_Jena_Abraham_hardware_verification_innovations) covers how the fast links he describes get tested.
- [Building Robust GPU Performance Validation into CI/CD Pipelines for AI Infrastructure](https://www.conf42.com/DevOps_2026_Mohit_Gupta_gpu_ci_validation) is the software side: checking that the accelerators deliver what the spec sheet says.

[Watch FNU Parshant's talk](https://www.conf42.com/DevOps_2025_FNU_Parshant_devops_cloud_performance)

[Watch the talk on YouTube](https://youtu.be/kxPHi4YBRSU).

## Watch the talk

[Scaling DevOps Infrastructure: Lessons from HPC Architecture for Cloud-Native Performance and Efficiency](https://www.conf42.com/DevOps_2025_FNU_Parshant_devops_cloud_performance) at Conf42 DevOps 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

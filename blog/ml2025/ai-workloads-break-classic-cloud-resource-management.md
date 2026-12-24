# AI workloads break the resource management you already have

Conf42 Blog, 2026-11-29. https://www.conf42.com/blog/ml2025/ai-workloads-break-classic-cloud-resource-management

In short: Shreya Gupta of the University of Southern California at Conf42 Machine Learning 2025 on profiling, scheduling and autoscaling AI workloads in the cloud.

A training job and an inference endpoint built on the same model can want completely different hardware an hour apart, and most cloud schedulers were never designed for that. At Conf42 Machine Learning 2025, Shreya Gupta of the University of Southern California surveyed how resource allocation for AI workloads works today: profiling, scheduling, autoscaling, virtualisation, cost and security, plus the honest bit about where prediction accuracy falls apart.

It's a survey talk, closer to a well-organised literature review than a war story, and it's useful precisely because it puts every layer of the stack on one page.

## Know the workload before you place it

Gupta starts with why AI is different: big swings in resource needs, dependence on GPUs or TPUs, sensitivity to latency and throughput, and behaviour that changes by phase (training versus inference). Allocation therefore starts with profiling, and she walks through four approaches:

- **Static analysis** of the model architecture and hyperparameters before execution, which she puts at roughly 80 to 85% precision for established workloads.
- **Historical pattern analysis** on past telemetry, using time-series methods to forecast demand.
- **Online monitoring** of compute saturation, memory bandwidth and I/O at runtime.
- **Hybrid approaches** combining the three.

The caveat she flags is the interesting one: for genuinely new workload patterns, accuracy can slide to the 60 to 65% range. Your profiler is only as good as its memory of jobs like this one.

## Scheduling is NP-hard, so everyone cheats politely

The scheduler section covers priority-based preemption, fair-share allocation for multi-tenant clusters, deadline-aware scheduling for production pipelines and approximation algorithms for the multi-dimensional packing problem. Optimal allocation across CPU, GPU, memory and network is NP-hard, so real systems run heuristics that trade theoretical guarantees for decisions made in time. That's a candid framing for a field that tends to oversell "intelligent" schedulers.

## Autoscalers that ace the lab and stumble in prod

Her autoscaling architecture has three layers: monitoring that collects multi-dimensional telemetry, an analysis engine (often reinforcement learning) that decides when to scale, and an execution layer that adds VMs, changes replica counts or edits limits. She notes these systems can reach around 95% prediction accuracy in controlled tests and drop as low as 72% when real traffic does something unexpected.

She also separates vertical scaling (bigger instances, GPU partitioning, memory ballooning, limited by hardware and by applications that dislike resources shifting under them) from horizontal scaling (more instances, limited by coordination overhead and diminishing throughput gains).

## Kubernetes wins, and you pay for it

Kubernetes is her default orchestrator for AI, outperforming alternatives such as Docker Swarm at large scale, but with real operational complexity and a training burden. The virtualisation section covers hardware-assisted CPU virtualisation, second-level address translation and NUMA awareness, SR-IOV for I/O, and GPU sharing via partitioning and time-slicing, with the warning that I/O-heavy jobs still feel the overhead.

## Cost and security close the loop

On cost she lists VM allocation policies, workload placement across zones and regions, right-sizing and commitment discounts, and notes that typical cloud utilisation of 30 to 45% can rise to 65 to 75% with better policies, while admitting those figures assume idealised flexibility. On security: isolation, least-privilege authorisation for whatever makes allocation decisions, continuous validation, and side-channel protection when tenants share GPUs.

The closing look ahead is worth the wait: automated workload fingerprinting, energy-aware scheduling, and carbon-aware computing that runs jobs when the grid is greenest.

## Who should watch

Platform engineers starting to host GPU workloads, and anyone who needs a vocabulary map before reading the scheduling papers. If you already run Kueue or Volcano in anger, you'll know most of it, but the accuracy caveats are a good sanity check against vendor slides.

## Related Conf42 talks

- Nishant Modak on [which workload owns a GPU metric](https://www.conf42.com/MLOps_2026_Nishant_Modak_gpu_workload_metric), the attribution problem under all of this.
- Piotr Zaniewski on [multi-tenant, multi-scheduler GPU sharing with vCluster](https://www.conf42.com/Kube_Native_2025_Piotr_Zaniewski_sandboxes_gpu_multitenant).
- Chris Nesbitt-Smith on [proactive cluster autoscaling in Kubernetes](https://www.conf42.com/Cloud_Native_2023_Chris_NesbittSmith_proactive_cluster_autoscaling_kubernetes).

[Watch Shreya Gupta's talk](https://www.conf42.com/Machine_Learning_2025_Shreya_Gupta_innovation_challenges_workloads)

[Watch the talk on YouTube](https://youtu.be/D4nUV4n0NRE).

## Watch the talk

[Resource Management Innovation for AI Workloads in Cloud Computing: Challenges & Future](https://www.conf42.com/Machine_Learning_2025_Shreya_Gupta_innovation_challenges_workloads) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

# Fintech ML on Kubernetes is a GPU utilisation problem first

Conf42 Blog, 2026-12-01. https://www.conf42.com/blog/sre2025/fintech-ml-kubernetes-gpu-sre

In short: Srinivas Reddy Mosali of Visa at Conf42 SRE 2025 on SRE strategies for ML workloads on Kubernetes, from MIG partitioning and custom autoscaling to spot instances.

The most expensive thing in your ML cluster is often a GPU doing nothing. At Conf42 Site Reliability Engineering (SRE) 2025, Srinivas Reddy Mosali, Senior Consultant and Systems Engineer at Visa, framed fintech reliability as an infrastructure efficiency problem: AI and ML workloads on Kubernetes are resource-hungry and unpredictable, and running the containers is easy while running them well is not.

Despite the title, this is not a startup war story. It is a dense catalogue of techniques for GPU-backed ML platforms, with a financial-services lens on availability and cost.

## Squeeze the GPU before buying another one

Mosali starts at the hardware. Three levers:

- **Multi-instance GPU (MIG)** on NVIDIA A100 and H100 cards, carving one GPU into isolated instances so several inference workloads can share it.
- **CUDA-level memory management** to cut fragmentation and use tensor cores better, which he says matters most for vision-heavy models such as ID verification and biometric fraud detection.
- **Lower precision for inference.** FP32 is often unnecessary; FP16 or INT8 shrinks the memory footprint substantially.

## The HPA doesn't know what a model is

The autoscaling section is the most practical. The out-of-the-box Kubernetes Horizontal Pod Autoscaler knows CPU and pod counts, not machine learning. His fix is a custom metrics pipeline through Prometheus adapters, exposing ML signals such as queue depth, batch processing duration and GPU memory pressure to the autoscaler.

Around that he layers workload profiling from historical telemetry, predictive scaling with warm pools for recurring jobs like end-of-day retraining and batch scoring, and buffer management: deliberately keeping some GPU headroom during critical windows such as trading sessions or holiday peaks, then scaling down harder afterwards. That last one is an SRE trade-off stated plainly; a little waste is the price of availability in finance.

## Schedule like the network is the bottleneck

For distributed training, Mosali focuses on orchestration. Topology-aware scheduling uses node affinity to keep jobs on nodes linked by NVLink or fast PCIe. Distributed frameworks such as TensorFlow multi-worker get tuned to the actual infrastructure. Priority-based preemption keeps high-priority jobs from queuing behind low-priority ones on shared clusters; he calls it air traffic control for GPUs.

Node pools follow the same logic: separate pools per GPU type (A100s in one, V100s in another) enforced with taints and tolerations, CPU-to-GPU-to-memory ratios matched to inference versus training, and nodes with InfiniBand or NVLink grouped together. Multi-team fairness comes from namespaces, resource quotas and guaranteed minimums for every team.

## Storage, spot and observability

Two more sections round it out. Storage: distributed file systems like GPFS for small, fragmented ML files, in-memory caching between persistent storage and compute, and automated hot/cold tiering behind a unified namespace. Cost: classify jobs by fault tolerance, checkpoint so reclaimed spot instances resume cleanly, and mix spot and on-demand dynamically.

The observability model is a four-layer pyramid: historical data for capacity planning, resource utilisation, ML-specific performance insights such as throughput and training loss, and root cause analysis that correlates GPU spikes with specific training phases.

The talk's improvement figures (cost, training speed, GPU usage, SLA attainment) are credited to a case study and real-world tests that are not detailed further, so take them as motivation.

## Who should watch

Platform and SRE engineers running GPU workloads on Kubernetes, especially in shared, multi-team clusters. The four-step roadmap at the end (baseline metrics, quick wins like right-sized limits, then advanced tactics, then continuous refinement) is a sensible order of work.

## Related Conf42 talks

- [Running vLLM Inference on Kubernetes Across Clouds: A Production-Ready GPU Blueprint](https://www.conf42.com/MLOps_2026_Kosseila_Haddalene_vllm_kubernetes_gpu) by Kosseila Haddalene applies the same GPU scheduling questions to LLM serving.
- [Instant KAI Sandboxes with vCluster: Multi-Tenant, Multi-Scheduler GPU Sharing](https://www.conf42.com/Kube_Native_2025_Piotr_Zaniewski_sandboxes_gpu_multitenant) by Piotr Zaniewski goes deeper on multi-team GPU sharing.
- [Which Workload Owns This GPU Metric?](https://www.conf42.com/MLOps_2026_Nishant_Modak_gpu_workload_metric) by Nishant Modak tackles the attribution gap in GPU observability.

[Watch Srinivas Reddy Mosali's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Srinivas_Reddy_Mosali_beyond_uptime_revolutionizing)

[Watch the talk on YouTube](https://youtu.be/wAWyJMwWuO4).

## Watch the talk

[Beyond Uptime: Revolutionizing Fintech Reliability Through SRE Innovation](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Srinivas_Reddy_Mosali_beyond_uptime_revolutionizing) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

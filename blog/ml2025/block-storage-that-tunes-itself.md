# Block storage that predicts its own capacity and moves its own data

Conf42 Blog, 2026-11-29. https://www.conf42.com/blog/ml2025/block-storage-that-tunes-itself

In short: Venkatachala Nivas Chainuru at Conf42 Machine Learning 2025 on ML for block storage, from predictive capacity and intelligent tiering to phased rollout.

Most block storage arrays are configured once and then left alone until someone files a ticket. Venkatachala Nivas Chainuru, of California State University Northridge, argued at Conf42 Machine Learning 2025 that static configuration and manual management can't keep up with enterprise data growth, and that ML-driven storage, which forecasts capacity, places data by access pattern and tunes itself, is the way out.

## Why static stops working

He points at the sectors under the most pressure: healthcare, manufacturing with IoT telemetry, and financial institutions with transaction records and compliance archives. They combine fast growth with mission-critical workloads and regulation, which is the worst mix for a storage team adjusting LUNs by hand.

## Forecast before you buy

The first pillar is predictive analytics over historical usage, workload characteristics and infrastructure telemetry. Chainuru cites storage utilisation rising from an industry average of 48% to 72%, with procurement costs reduced by up to 35% through more precise capacity planning. That is the most persuasive figure for anyone who has bought a shelf of disks "just in case".

## Let the system shuffle the tiers

The second pillar is intelligent tiering. His model is a hybrid pool: 5 to 15% high-performance drives, a mix of standard SSDs and high-capacity drives, and cheap archival storage, presented as one system. Models move data between tiers based on access patterns and performance needs. He cites storage cost reductions of 19 to 37% for organisations that adopt it. A performance optimisation engine then adjusts configuration parameters in real time as workloads shift.

## Three kinds of learning, three jobs

The talk's clearest section maps ML families to storage problems:

- **Supervised learning** for predictive failure analysis, reading device health metrics to spot failing hardware before it hurts, with accuracy improving as failure history accumulates.
- **Unsupervised learning** for workload characterisation, clustering I/O by request size, read/write ratio and timing, which matters when new applications appear often.
- **Reinforcement learning** for tuning, treating storage management as a sequence of decisions scored by their effect on performance.

The data to feed this comes from multi-layered monitoring that combines infrastructure and application metrics, block-level metadata (timestamps, operation types, latencies), and local aggregation with adaptive sampling so telemetry doesn't eat the bandwidth it is meant to save.

## Roll it out in phases

Integration advice is pragmatic. Add a storage virtualisation layer so optimisation can target specific workloads while the rest runs as before; integrate through APIs with existing IT automation; and start with monitoring and analytics before letting the system take automated actions, keeping clear fallback procedures while you build confidence in the models. That last step is the one most worth copying: let it recommend for a while before you let it act.

## Who should watch

Storage and infrastructure engineers, and SREs who own capacity planning, who want a structured view of where ML fits into block storage. It is a conceptual overview without a product demo, so pair it with your vendor's documentation.

## Related Conf42 talks

- Venkatachala Nivas Chainuru on [optimising hybrid object storage](https://www.conf42.com/Golang_2025_Venkatachala_Nivas_Chainuru_storage_scalability_performance), the object-storage counterpart.
- Gopinath Govindarajan (Deloitte Consulting) on [quantum-accelerated storage systems](https://www.conf42.com/Quantum_Computing_2025_Gopinath_Govindarajan_quantum_storage_systems).
- Gustavo Amigo (Amazon Prime Video) on [Python and ML for cloud infrastructure optimisation](https://www.conf42.com/Python_2024_Gustavo_Amigo_cloud_infrastructure_optimization).

[Watch Venkatachala Nivas Chainuru's talk](https://www.conf42.com/Machine_Learning_2025_Venkatachala_Nivas_Chainuru_storage_block_management)

[Watch the talk on YouTube](https://youtu.be/lWXHq3hze8A).

## Watch the talk

[Revolutionizing Data Management: The Role of AI-Optimized Block Storage in Exponential Growth](https://www.conf42.com/Machine_Learning_2025_Venkatachala_Nivas_Chainuru_storage_block_management) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

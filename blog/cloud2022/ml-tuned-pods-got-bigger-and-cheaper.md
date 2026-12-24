# The ML made the pods bigger, and the bill dropped by half

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/cloud2022/ml-tuned-pods-got-bigger-and-cheaper

In short: Giovanni Paolo Gibilisco (Akamas) at Conf42 Cloud Native 2022 on ML tuning of Kubernetes and JVM settings together to cut cost within SLOs

The cheapest configuration for one Java microservice turned out to be a bigger pod, not a smaller one. At Conf42 Cloud Native 2022, Giovanni Paolo Gibilisco, Head of Engineering at Akamas, showed how an ML-driven optimisation of nine Kubernetes and JVM parameters found a setup that ran a business-critical service at almost half the baseline cost, with the latency spikes gone, after 34 experiments and about 19 hours.

Before the case study, he spends the first half on the Kubernetes resource model, and that part is worth the watch on its own.

## Why is Kubernetes tuning so easy to get wrong?

He walks through the facts in order:

- **Requests drive capacity, not usage.** Kubernetes schedules on requests with no overcommit, so a cluster can be full while CPU utilisation sits at 10%.
- **CPU and memory limits fail differently.** Hit the CPU limit and the container is throttled; hit the memory limit and it's killed. No slow swapping, the pod just disappears.
- **Throttling starts early.** Gibilisco said at Conf42 Cloud Native 2022 that in Akamas' lab research they "found that cpu throttling start when cpu usage is as low as 30% of the limit", because of how the Linux kernel enforces CPU limits. That means latency spikes and SLO breaches with no obvious CPU pressure.
- **Removing limits isn't the fix.** Engineers at Buffer dropped CPU limits and got lower latency, but one runaway container can then starve its neighbours or even make the kubelet unresponsive.
- **The VPA only sees resource usage.** In their test, the Vertical Pod Autoscaler saw CPU below 50%, halved the CPU request, and the service's latency shot through its SLO. It doesn't know response time exists.

## The case: a B2B authorisation service on Azure

The real-world example is a European vendor of accounting, payroll and business management software, running Java microservices on Azure and AWS Kubernetes services. The target was a business-critical B2B authorisation service on Azure. Goal: minimise cloud cost. Constraint: throughput, response time and error rate may not degrade more than 10% against the baseline.

The ML could touch nine parameters at once: CPU and memory requests and limits on the container, plus five JVM options including heap sizes, garbage collector and heap region size. Each iteration was automated in five steps: apply the configuration through the Kubernetes API, run the customer's existing JMeter load test, collect KPIs from Elastic APM, score the run on Azure prices, and let the optimiser pick the next candidate.

## What the baseline was doing wrong

The baseline asked for 1.5 CPUs and 3.42 GB of memory, with limits of 2 CPUs and 4.39 GB. The JVM had a 0.5 GB minimum heap and a 4 GB maximum, so the heap could outgrow the memory request. Autoscaling ran through KEDA on CPU and memory, with thresholds measured against requests, not limits.

Under load, two things went wrong. Every scale-out caused a big response time spike, because a fresh JVM starting up burns CPU and gets throttled. And after the load dropped, the replicas never scaled back in: memory use stayed above the threshold relative to the request, partly because the max heap sat above it. You pay for idle pods and still breach the SLO.

## The counterintuitive winner

The best configuration, found at experiment 34, raised both CPU and memory requests and limits. The max heap went up 20% but now sat inside a 5 GB memory request, and the min heap was set close to the max to avoid garbage collection churn at startup. One pod carried the full load test, autoscaling never fired, and response time stayed within the SLO with no spikes. A fixed bigger pod beat a smaller pod that kept triggering scale-outs.

A second configuration, found at experiment 14 after about 8 hours, went the other way: a much smaller CPU request, still a large memory request, and the parallel garbage collector. It was cheaper than the baseline, more resilient (the scale-out spike was under half the baseline's) and it scaled back to one replica properly. Different goals, opposite shapes, which is his point about why humans struggle to do this by hand.

## Who should watch

SREs and platform engineers who set requests and limits by copying the last service's YAML, and anyone running JVMs in containers. The first half is vendor-neutral and teaches the resource model well; the second half shows Akamas' approach on a real customer.

## Related Conf42 talks

- Stefano Doni on [ML-driven automated performance tuning](https://www.conf42.com/Site_Reliability_Engineering_2021_Stefano_Doni_MLdriven_automated_performance_tuning) at Conf42 SRE 2021.
- Raja Ganesan on [cluster autoscaling with Karpenter](https://www.conf42.com/Cloud_Native_2022_Raja_Ganesan_cluster_autoscaling_karpenter), from the same event.
- Michael Levan on [Kubernetes cost and resource optimization](https://www.conf42.com/Kube_Native_2023_Michael_Levan_cost_resource_optimization) at Conf42 Kube Native 2023.

[Watch Giovanni Paolo Gibilisco's talk](https://www.conf42.com/Cloud_Native_2022_Giovanni_Paolo_Gibilisco_ml_automatically_tune_k8s_apps)

[Watch the talk on YouTube](https://youtu.be/31Gw8UoYVbU).

## Watch the talk

[Cheap or Fast? How we got both by leveraging ML to automatically tune K8s apps](https://www.conf42.com/Cloud_Native_2022_Giovanni_Paolo_Gibilisco_ml_automatically_tune_k8s_apps) at Conf42 Cloud Native 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

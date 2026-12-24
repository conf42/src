# Kubernetes cost optimisation starts with scaling down, not with a tool

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/kubenative2023/kubernetes-cost-scale-down-not-only-up

In short: Michael Levan at Conf42 Kube Native 2023 on Kubernetes cost and resource optimisation, why scale-down matters, and a self-hosted vs SaaS tool demo

If you run 20 worker nodes and have never needed more than six, the fix is not a dashboard. At Conf42 Kube Native 2023, Michael Levan, consultant, trainer and content creator, gives a short, practical take on cost and resource optimisation in Kubernetes: the money follows the resources, scaling down matters as much as scaling up, and saving money is never worth a slower cluster. He then installs two optimisation tools, one you run yourself and one SaaS, to show what the trade-off looks like.

It is a quick talk, roughly half principles and half demo, aimed at engineers who have been asked to cut the bill and aren't sure where to start.

## Why should engineers care about money?

Levan finds the FinOps wave a little ironic. Ten-plus years ago, as a sysadmin and even on the help desk, he worked closely with finance on budgets and specs, and he has seen IT directors report to the CFO. IT was always the department that spent money; what has changed is that the business now runs on technology.

His one hard rule: save money, but not at the cost of performance. Scaling three worker nodes down to one to save money is a mistake, because "it's going to mess up performance on the cluster." Cost work that breaks the environment is not optimisation.

## Isn't the cloud unlimited anyway?

No. On-prem, an extra server means a reseller, shipping, racking and configuration. In the cloud the limits are quieter but real: regional caps and quotas. He recalls an Azure region about a month before the talk where the storage account service ran out of capacity, so nobody could create new storage accounts there.

Resource optimisation, then, is making sure what runs is needed. In the 20-nodes-for-a-peak-of-six example, keep a couple spare for spikes to seven or eight and drop the rest. The same applies to applications, network and storage: over-allocating and under-allocating both cost you.

## Scaling down is half of autoscaling

Teams tend to think of scalability as scaling up. His example is an e-commerce site: Cyber Monday needs two or three extra worker nodes, but for six or eight months of the year those nodes sit idle and you are paying for them. Scaling back down is "arguably just as important as scaling up." His shortest summary of cost work: don't spend unless you absolutely have to. Get resources right and cost optimisation mostly takes care of itself in the background.

## Self-hosted or SaaS?

He lists the field: CAST AI, StormForge, plus the native tools in AWS, GCP and Azure. Then two installs on an AKS cluster with at least two nodes:

- **A self-hosted platform.** Download the installer for your OS, run it, pick the environment (AKS here), a cluster name and a domain suffix (set a real one in production), then `kubectl port-forward` and log in with the default admin credentials. Capable, he says, but you own running it.
- **StormForge, as SaaS.** Name the environment in the portal, copy the generated Helm values into a values.yaml, `helm install`, and the verify step passes in about 10 to 15 seconds. The portal shows current versus optimised requests and efficiency by cluster, namespace and workload, plus paid Optimize Pro features and performance testing for benchmarks. It is a paid product.

On a demo cluster there is nothing to optimise yet, so the dashboards are mostly empty. The point is the operating model: pay for SaaS and have it managed, or run it yourself.

## Who should watch

Engineers and team leads starting Kubernetes cost work who want the reasoning before the tooling. If you need deep rightsizing techniques or VPA tuning, pair it with the talks below.

## Related Conf42 talks

- Aritra Ghosh on [shrinking Kubernetes cost](https://www.conf42.com/Observability_2025_Aritra_Ghosh_shrinking_kubernetes_cost) at Conf42 Observability 2025.
- Piyush Mattoo and Dariush Azimi on [Karpenter for Kubernetes optimisation](https://www.conf42.com/Kube_Native_2024_Piyush_Mattoo_Dariush_Azimi_karpenter_kubernetes_optimization).
- Prathamesh Sonpatki on [cost instrumentation](https://www.conf42.com/DevOps_2023_Prathamesh_Sonpatki_cost_instrumentation).

[Watch Michael Levan's talk](https://www.conf42.com/Kube_Native_2023_Michael_Levan_cost_resource_optimization)

[Watch the talk on YouTube](https://youtu.be/0ZqYX5pEFOo).

## Watch the talk

[Cost and Resource Optimization In Kubernetes](https://www.conf42.com/Kube_Native_2023_Michael_Levan_cost_resource_optimization) at Conf42 Kube Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

# Azure Chaos Studio, from resource provider to 99% CPU in one sitting

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/sre2024/azure-chaos-studio-from-zero

In short: Peter De Tender (Microsoft) at Conf42 SRE 2024 on Azure Chaos Studio, a portal walkthrough from enabling targets to CPU pressure and AKS pod chaos

Peter De Tender, Business Program Manager and Azure Technical Trainer at Microsoft, spends his Conf42 SRE 2024 session building chaos experiments in Azure Chaos Studio live in the portal: register the resource provider, onboard a VM and an AKS cluster as targets, hammer two VMs with 99% CPU for ten minutes, kill a process, then let Chaos Mesh restart pods. If you run on Azure and have been meaning to try chaos engineering, this is the half hour that gets you to a first experiment.

It is a product walkthrough by a Microsoft trainer, and it is honest about that. It is also funny, which helps.

## Why break things on purpose?

He starts with the definition from the Principles of Chaos: experimenting on a system to build confidence in its ability to withstand turbulent conditions in production. Peter De Tender said at Conf42 SRE 2024 that it is "the official definition coming from the principles of chaos, which if you ask me could be the name of a rock band."

His running example is the curious case of CPU pressure. A workload runs fine for months, then the CPU spikes and the database or web app falls over. The CPU is rarely the root cause: latency in a database update or a network path that stops writes can be what pins it. And the system is never one VM. It is scale sets, AKS, Cosmos DB, Service Bus and serverless, sometimes across Azure, AWS, Google Cloud and on-prem at once. He also puts the DevOps engineer on the list of failure sources, with the Friday-afternoon release as evidence.

He is clear that chaos engineering is not new. Netflix engineers started it around 2008 while moving from their own data centers to the public cloud. In his view it is not DevOps 3.0, just a tool every DevOps team should carry.

## How is a Chaos Studio experiment built?

Chaos Studio is chaos engineering as a service: you inject faults into Azure workloads. There are two kinds of fault:

- **Service-direct** faults need no agent. Cosmos DB, Key Vault, network security groups and AKS work this way.
- **Agent-based** faults run inside Windows or Linux virtual machines through an installed agent.

An experiment is itself an Azure resource, so you can deploy it with ARM templates or Bicep. Inside it, steps run sequentially; each step holds branches that run in parallel; each branch holds actions such as a fault or a wait. Targets are grouped into selectors. That is the whole model, and he says as much: deploy resources, create experiments, run them.

## What does the demo actually show?

The setup steps are the part most tutorials gloss over, and he does them all:

1. Register the Chaos provider under the subscription's resource providers.
2. Enable targets: an Ubuntu VM (agent-based) and an AKS cluster, with Cosmos DB enabled service-direct.
3. Create a managed identity for Chaos Studio, not for the target VM, and connect Application Insights for the metrics.
4. Build the experiment: CPU pressure at 99% for ten minutes on two VMs (a web server and a database box), then a second step that kills a process.

Why 99 and not 100? His answer: "once it reaches 100% cpu, it's typically crashing the server."

The fault library is broad: VM and scale set shutdown, Cosmos DB failover and request unit throttling, Key Vault access denial, memory pressure, service stops and a set of AKS faults that come from the open source Chaos Mesh. For the AKS ones you translate the Chaos Mesh YAML into JSON for the experiment.

Then the demo does what demos do. The experiment fails because the role assignment didn't save, which turns into the best lesson of the session: the experiment's identity needs permission on the target, and Reader is all it needs. He switches to an earlier run that ran from 4:46 to 4:56, exactly ten minutes, and completed. The AKS experiment then stops and restarts pods while `kubectl get pods` shows them cycling.

One practical gotcha from the preview he used: the portal didn't show the JSON of a Chaos Mesh fault in edit mode, so keep your fault snippets somewhere else.

## Who should watch

Azure engineers and SREs who want to get from zero to a running chaos experiment without reading the whole docs set first. If you already run Chaos Mesh or Litmus on AKS, the value is in seeing how Chaos Studio wraps them in Azure resources and RBAC. The talk doesn't cover experiment design or steady-state hypotheses in depth.

## Related Conf42 talks

- John Engel-Kemnetz on [Azure Chaos Studio](https://www.conf42.com/Chaos_Engineering_2022_John_EngelKemnetz_azure_chaos_studio) at Conf42 Chaos Engineering 2022.
- Samuel Baruffi on [AWS Fault Injection Simulator](https://www.conf42.com/Chaos_Engineering_2023_Samuel_Baruffi_cloud_aws_fault_injection_simulator_fis) at Conf42 Chaos Engineering 2023.
- Hareesh Iyer on [practical chaos engineering for fault-tolerant systems](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Hareesh_Iyer_chaos_engineering_practical), also at Conf42 SRE 2024.

[Watch Peter De Tender's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Peter_De_Tender_stresstesting_azure_chaos)

[Watch the talk on YouTube](https://youtu.be/ZjNN4av54e8).

## Watch the talk

[Stress-testing Azure Resources using Chaos Studio](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Peter_De_Tender_stresstesting_azure_chaos) at Conf42 Site Reliability Engineering (SRE) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

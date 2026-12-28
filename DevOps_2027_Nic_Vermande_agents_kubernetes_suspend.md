# Your Agents Are Asleep: Suspend-to-Zero and the Wake-Up Burst on Kubernetes

A talk at [Conf42 DevOps 2027](https://www.conf42.com/devops2027) by [Nic Vermande](https://www.conf42.com/speaker_Nic_Vermande) (Senior Developer Advocate @ ScaleOps), January 21 2027. Page: https://www.conf42.com/DevOps_2027_Nic_Vermande_agents_kubernetes_suspend

## Abstract

Most AI agents behave like sessions. They burst for a few seconds, wait on the model for minutes, and hold state you can't lose. So why do we still run them like web services, one replica always on and an HPA reading CPU? Well, the Kubernetes Agent Sandbox project now lets you suspend an idle agent to zero and restore it from a snapshot. And we built a lab to measure what that costs.

On GKE with gVisor, a resumed agent was calling its tools 2.0 s after the resume, with memory and files intact in 15 of 15 runs. Its MCP connection dropped every time, though. Then we woke agents in bulk: one took 1.8 s at the median, twenty took 9.8 s. You'll leave with a resume checklist for your agent code and a way to size a warm pool for the burst.

## How to cite this talk

Nic Vermande, "Your Agents Are Asleep: Suspend-to-Zero and the Wake-Up Burst on Kubernetes", Conf42 DevOps 2027, January 21 2027. https://www.conf42.com/DevOps_2027_Nic_Vermande_agents_kubernetes_suspend

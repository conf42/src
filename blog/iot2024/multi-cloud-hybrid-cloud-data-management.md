# Multi-cloud or hybrid cloud for your data? A short field guide

Conf42 Blog, 2026-12-08. https://www.conf42.com/blog/iot2024/multi-cloud-hybrid-cloud-data-management

In short: Prashanth Reddy Kora (Centene Corporation) at Conf42 IoT 2024 on when multi-cloud and hybrid cloud help data management, and the costs they add

Spreading your data across clouds buys you resilience and leverage, and charges you in complexity. At Conf42 Internet of Things (IoT) 2024, Prashanth Reddy Kora, Cloud Database Engineer at Centene Corporation, gave a compact overview of multi-cloud and hybrid cloud architectures for data management: what each model is for, what each costs you, and the four practices that keep them sane.

A note on scope before you press play. The abstract promises IoT case studies; the talk itself is a short, general primer on cloud architecture strategy, with industry statistics and no case studies or demos. It is a good ten-minute orientation for someone new to the trade-offs, and not much more.

## Why is everyone suddenly in more than one cloud?

Kora's numbers, all from industry surveys he names: Gartner expects 95% of new digital workloads to be deployed on cloud-native platforms by 2025, IDC puts the global datasphere at 175 zettabytes by 2025, and Flexera's 2023 survey found 87% of enterprises with a multi-cloud strategy and 72% embracing hybrid cloud. A HashiCorp survey he quotes has 76% of organisations using multiple clouds.

The two models solve different problems, and the talk is clearest when it separates them.

## Multi-cloud: a hedge against one vendor

Multi-cloud means using services from several providers. The benefits he lists are redundancy (better disaster recovery and less downtime risk), vendor flexibility (pick the best service from each), cost optimisation through pricing competition, and performance from distributing workloads. In the HashiCorp numbers, 63% cite improved disaster recovery and 45% cost savings.

The bill comes as operational complexity. Security policies have to stay consistent across providers, integrating data between clouds is hard, cost monitoring has to span every provider, and you need people who know all of them. Anyone who has tried to keep IAM roles equivalent across two clouds will nod along.

## Hybrid cloud: keep the crown jewels at home

Hybrid cloud combines on-premises infrastructure with private and public cloud. For data management, he argues, it's the more interesting model, because it lets you:

- **Keep data sovereign.** Sensitive data stays on premises or in a private cloud to meet regulatory requirements.
- **Burst for peaks.** Public cloud capacity takes the spikes.
- **Migrate legacy gradually.** Move old systems over time without breaking operations.
- **Archive cheaply.** Push rarely accessed data to lower-cost public storage tiers.

He cites Nutanix's 2023 survey: 87% of IT decision-makers consider hybrid cloud the ideal IT model, with adoption expected to grow 39% over the next five years. The challenges mirror multi-cloud: integrating on-prem with cloud services, security and compliance across environments, cost monitoring and skills.

## What keeps either model from becoming a mess?

Four practices, the closest the talk gets to a checklist:

1. **Data governance**: clear frameworks for managing data across every platform.
2. **Integration tools** that work between providers.
3. **Cloud-agnostic technologies**, so you are not just swapping one lock-in for another.
4. **Continuous optimisation**: keep monitoring performance and cost, because the right placement changes as needs do.

"Overcoming these challenges requires a careful planning," Prashanth Reddy Kora said at Conf42 IoT 2024, and the talk's main message is that skilled people and tooling decide whether these architectures pay off. He closes with a market projection of $44.6 billion for multi-cloud by 2027.

## Who should watch

Engineers and managers about to move from a single cloud to a multi-cloud or hybrid setup who want the vocabulary and the standard trade-offs in one place. If you already run databases across clouds, you will want the deeper talks below.

## Related Conf42 talks

- Adithya Sirimalla on [multi-cloud databases and resilience](https://www.conf42.com/Incident_Management_2025_Adithya_Sirimalla_multicloud_databases_resilience) at Conf42 Incident Management 2025.
- Arun Pandiyan Perumal on [monitoring multi-cloud with observability](https://www.conf42.com/Cloud_Native_2025_Arun_Pandiyan_Perumal_monitoring_multicloud_observability) at Conf42 Cloud Native 2025.
- Perumalsamy Ravindran on [multi-cloud infrastructure as code with Terraform](https://www.conf42.com/DevSecOps_2026_Perumalsamy_Ravindran_terraform_multicloud_iac) at Conf42 DevSecOps 2026.

[Watch Prashanth Reddy Kora's talk](https://www.conf42.com/Internet_of_Things_IoT_2024_Prashanth_Reddy_Kora_cloud_database)

[Watch the talk on YouTube](https://youtu.be/ouBBgadBCr0).

## Watch the talk

[Optimizing IoT Data Management: Harnessing Cloud Database Systems for Scalability, Cost-Efficiency, and Security](https://www.conf42.com/Internet_of_Things_IoT_2024_Prashanth_Reddy_Kora_cloud_database) at Conf42 Internet of Things (IoT) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

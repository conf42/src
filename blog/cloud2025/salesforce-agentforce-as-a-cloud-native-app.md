# Salesforce and Agentforce, read as a cloud-native application

Conf42 Blog, 2026-12-05. https://www.conf42.com/blog/cloud2025/salesforce-agentforce-as-a-cloud-native-app

In short: Pradeep Reddy Guttha of Vertex Pharmaceuticals at Conf42 Cloud Native 2025 explains Salesforce's platform and Agentforce through cloud-native principles.

Most people meet Salesforce as a CRM screen, not as a distributed system. At Conf42 Cloud Native 2025, Pradeep Reddy Guttha, Architecture & Strategy Associate Director at Vertex Pharmaceuticals, flipped that view: he walked through the Salesforce platform, and its Agentforce AI agents, as an example of a cloud-native application built on containers, Kubernetes, multi-cloud and metadata.

Pradeep speaks as an enterprise architect who works with Salesforce, not as a Salesforce employee, and the talk is a short overview, about fifteen minutes. It is useful as a mental model of what sits under a SaaS platform you probably already depend on.

## The cloud-native checklist, applied to a SaaS giant

He starts from the standard principles (containerisation, microservices, orchestration, provisioning and automation) and maps each onto Salesforce:

- **From monolith to microservices.** Salesforce moved to containerised microservices managed by Kubernetes, so individual components can scale independently.
- **Kubernetes everywhere.** Used across on-prem and public cloud deployments for consistent, automated delivery.
- **Hyperforce for multi-cloud.** The platform can be deployed on public clouds such as AWS, Google Cloud and Azure without major reconfiguration.
- **Metadata-driven design.** Much of the platform's behaviour is defined as metadata rather than hard-coded logic, which is what makes it so configurable and why integrations are relatively easy.

The metadata point is the one worth pausing on. It is the reason one multi-tenant platform can look completely different for each customer, and it is a design idea that transfers to internal platforms too. On scale, he credits distributed systems and scalable storage for letting the platform absorb large data volumes and user traffic, which is the same claim any multi-tenant platform team has to earn every day.

## Agentforce and the trust layer

The second half turns to AI. Salesforce's earlier Einstein work has been joined by Data Cloud and Agentforce, virtual agents for service, sales and marketing that work around the clock, whether as a chatbot or an on-demand support agent. Pradeep is explicit that he sees them as agents working alongside people rather than replacing their jobs.

He describes the LLM features as sitting on what Salesforce calls the Einstein Trust Layer, with data masking, dynamic grounding, an audit trail and demasking, all running on the same cloud-native infrastructure as the rest of the platform.

## Who should watch

Salesforce architects and admins who want to explain the platform's internals to infrastructure colleagues, and platform engineers curious how a large SaaS vendor maps onto the cloud-native playbook. Do not expect configuration examples or benchmarks; this is an orientation talk.

## Related Conf42 talks

- [Alba Rivas on elastic compute with Salesforce Functions](https://www.conf42.com/Cloud_Native_2022_Alba_Rivas_elastic_compute_salesforce_functions) at Conf42 Cloud Native 2022.
- [Anirudh Peri on Salesforce Government Cloud for the public sector](https://www.conf42.com/Golang_2025_Anirudh_Peri_salesforce_cloud_government) at Conf42 Golang 2025.
- [Jaymin Sutarwala on de-risking a legacy CRM migration with feature flags](https://www.conf42.com/Feature_Flags_2026_Jaymin_Sutarwala_crm_migration_salesforce) at Conf42 Feature Flags 2026.

[Watch Pradeep Reddy Guttha's talk](https://www.conf42.com/Cloud_Native_2025_Pradeep_Reddy_Guttha_salesforce_ecosystem_development), part of [Conf42 Cloud Native 2025](https://www.conf42.com/cloud2025).

[Watch the talk on YouTube](https://youtu.be/8zmKcLzTaAU).

## Watch the talk

[Salesforce Platform & AI Agentforce as a CloudNative App](https://www.conf42.com/Cloud_Native_2025_Pradeep_Reddy_Guttha_salesforce_ecosystem_development) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

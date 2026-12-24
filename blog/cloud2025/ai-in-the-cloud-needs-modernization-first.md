# Adding AI to a cloud system is mostly a modernisation job

Conf42 Blog, 2026-12-05. https://www.conf42.com/blog/cloud2025/ai-in-the-cloud-needs-modernization-first

In short: Radu Vunvulea of Endava at Conf42 Cloud Native 2025 on the services around the model: scaling, data catalogs, events, gateways and FinOps on Azure.

The model is the easy part. At Conf42 Cloud Native 2025, Radu Vunvulea, Vice President of Cloud Capabilities at Endava and a Microsoft Azure MVP, argued that putting AI into an existing cloud system is mostly an application modernisation exercise, and that the services around the model (scaling, data, events, gateways, cost control) decide whether it delivers value or just a bigger bill.

Radu works from Cluj-Napoca and uses Azure for his examples, while noting that each service has an AWS or Google Cloud counterpart. The talk is close to an hour and is an architect's talk: no model training, lots of diagrams of what surrounds the model.

## We have been here before, with analytics

His framing is an analogy. Around 2020, many teams lifted and shifted to the cloud with a data layer that was not ready for analytics. In 2025 he sees the same pattern with AI: systems migrated in a hurry, modernisation deferred, and now an AI workload putting pressure on all of it.

He also separates two ways of using AI on Azure. Azure OpenAI is for pre-trained models consumed through an API, no data scientists or MLOps required, and he reckons that covers most cases. Azure Machine Learning is for when you train, which makes the model its own project inside a bigger programme.

## Five areas to modernise

- **Scalability and bottlenecks.** The bottleneck often is not the AI but the flood of queries and events it sends to your APIs, which can knock over services downstream.
- **Data silos and governance.** If every factory has its own repository, decide how to build an AI-ready data lake, and catalog what you hold and who may see it. His example is the salary database: a chatbot must show managers only their own reports' data.
- **Innovation versus compliance.** Enough governance to be safe, enough freedom to experiment.
- **Cost.** He tells the story of switching on everything in Application Insights and finding, a few weeks later, that "Application Insights cost me almost as much as the computation and database."
- **Deployment agility.** Teams need to ship models and AI services to dev and test as often as they ship code.

## The services that make it work

His Azure shortlist: AKS with mixed node pools so GPU, memory-heavy and ARM workloads each land on the right nodes; serverless functions behind an event-driven design to absorb the triggers AI generates; Microsoft Fabric to keep data close to where the model runs; Application Gateway and load balancers to protect and balance AI endpoints; Event Hubs for streaming updates; and Purview for the data catalog and governance. FinOps (reservations, Azure Advisor, Azure Automation) rounds it off.

He shows Microsoft's own reference diagram, where Azure OpenAI is a small box surrounded by API Management, Key Vault, networking and access control. As he puts it, building a cloud solution is not only about building a virtual machine, and the same goes for AI.

## Who should watch

Cloud architects and platform leads asked to add AI to an existing estate, especially on Azure. The walk-through of an e-commerce monolith moving to microservices, modern data, DevOps, then AI and finally operations is a good template for a roadmap slide.

## Related Conf42 talks

- [Atif Siddiqui on enterprise flight with Azure Landing Zones](https://www.conf42.com/Cloud_Native_2024_Atif_Siddiqui_enterprise_flight_azure) at Conf42 Cloud Native 2024.
- [Ashif Anwar on event-driven patterns for Kubernetes on Azure](https://www.conf42.com/Kube_Native_2025_Ashif_Anwar_azure_eventdriven_patterns) at Conf42 Kube Native 2025.
- [Blaize Stewart on hacking retrieval-augmented generation systems](https://www.conf42.com/AI_Agents_2026_Blaize_Stewart_rag_security_injection) at Conf42 AI Agents 2026.

[Watch Radu Vunvulea's talk](https://www.conf42.com/Cloud_Native_2025_Radu_Vunvulea_data_infrastructure_algorithms), part of [Conf42 Cloud Native 2025](https://www.conf42.com/cloud2025).

[Watch the talk on YouTube](https://youtu.be/__q4kOP56AY).

## Watch the talk

[Reference Architecture of AI in the Cloud](https://www.conf42.com/Cloud_Native_2025_Radu_Vunvulea_data_infrastructure_algorithms) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

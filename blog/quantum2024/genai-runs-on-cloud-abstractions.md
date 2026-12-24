# Behind every ChatGPT prompt is a stack of cloud abstractions

Conf42 Blog, 2026-12-13. https://www.conf42.com/blog/quantum2024/genai-runs-on-cloud-abstractions

In short: Karan Khanna (Coupang) at Conf42 Quantum Computing 2024 on how IaaS, PaaS, SaaS and serverless shape private, hybrid and SaaS GenAI deployments

Type a prompt into ChatGPT and the model is the smallest part of what answers you. At [Conf42 Quantum Computing 2024](https://www.conf42.com/Quantum_Computing_2024_Karan_Khanna_cloud_ai_scalability), Karan Khanna, an engineer at Coupang, maps the rest: the GenAI building blocks, the cloud abstractions that host them, and the three ways organisations deploy the lot, from fully in-house to SaaS.

It's an introductory talk, presented as his personal views, and a good one if you need a clean mental model of where GenAI sits on top of cloud infrastructure. Despite the event, no quantum is involved.

## What actually has to run for a GenAI app?

Khanna lists the building blocks: foundation models (FMs), large language models as a subset of them trained on language, the trained model with its learned weights, inference code that bridges model and application, data pipelines for preprocessing and formatting, and an API or web layer to send prompts and receive output.

Then the parts nobody demos: monitoring and alerting, auto-scaling groups, load balancers, API gateways, integration services, CI/CD and regulatory and security gates. "When you go to chat GPT, for example, when you enter any text prompt, it doesn't give you the answer by itself," Karan Khanna said at Conf42 Quantum Computing 2024. It has a lot of moving pieces, and every one of them needs a home.

## Which cloud abstraction is which, in house-hunting terms?

His analogy works. IaaS (EC2, Azure VMs) is buying the land from a builder: you skip the regulatory pain but build the house yourself. PaaS (Heroku, Cloud Foundry) is getting the house without wiring the subnets and firewalls. SaaS (HubSpot, Salesforce, Shopify) is moving into a finished place you can customise but don't build. FaaS, or serverless (AWS Lambda, Google Cloud Functions), is renting a room: you bring a function, someone else owns the building.

## In-house, hybrid or SaaS?

This is the core of the talk:

- **In-house or private.** End-to-end control and end-to-end responsibility. Models, LLMs, app and service layer all in your own data centres, typically with an orchestrator such as Kubernetes, Borg, Tupperware or Mesos. Think autonomous driving teams training on NVIDIA hardware, or a healthcare provider keeping patient data entirely inside its walls. Defence fits here too.
- **Hybrid.** Bring third-party or open models (from Google's Model Garden, Vertex AI or SageMaker) and keep application and inference code in your own data centre. Khanna says this applies to most use cases.
- **SaaS.** Everything in the cloud with the right controls (GDPR and the like), as in Google's AI Studio. Low-code and no-code app builders are the newest extension: drag, drop, ship a chatbot.

## What do the abstractions buy you?

Efficient resource allocation (serverless and auto-scaling absorb spikes), streamlined CI/CD and integrations, and scalability. He cites a SageMaker-hosted content recommendation system serving millions of users, and two adoption figures: 92% of organisations deploy cloud-native technologies and 78% use Kubernetes for orchestration.

The industry section is brief. In healthcare, the GenAI tool Klara cut phone-based patient interactions by 50% and raised patient satisfaction by 30%. In creative work, DALL-E and Adobe Firefly put image generation in more people's hands.

## Who should watch

Engineers and managers new to GenAI infrastructure who want the deployment options laid out before choosing one. If you already run inference in production, you know this map; the related talks below go further.

## Related Conf42 talks

- Karan Khanna again, on [Rust for scalable GenAI systems](https://www.conf42.com/Rustlang_2024_Karan_Khanna_genai_scalable_systems_ai) at Conf42 Rustlang 2024.
- Venkatachala Nivas Chainuru on [virtualised GPUs for enterprise AI infrastructure](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Venkatachala_Nivas_Chainuru_streamlining_ai_infrastructure).
- Srikar Kompella on [quantum-enhanced multi-tenant SaaS architecture](https://www.conf42.com/Quantum_Computing_2025_Srikar_Kompella_quantum_saas_architecture).

[Watch the talk on YouTube](https://youtu.be/q_n5AGc6eM8).

## Watch the talk

[Leveraging Cloud Abstractions to Drive Generative AI: Scalability, Efficiency, and Diverse Applications](https://www.conf42.com/Quantum_Computing_2024_Karan_Khanna_cloud_ai_scalability) at Conf42 Quantum Computing 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

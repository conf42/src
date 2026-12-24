# Scaling generative AI means a portfolio, not one chatbot

Conf42 Blog, 2026-12-05. https://www.conf42.com/blog/llms2025/scaling-genai-architecture-design-principles

In short: Meethun Panda, Associate Partner at Bain & Company, at Conf42 LLMs 2025 on design principles, a layered stack and team roles for scaling generative AI.

Building one chatbot is a project; running dozens of generative AI use cases across a company is an architecture. At Conf42 Large Language Models 2025, Meethun Panda, Associate Partner at Bain & Company, laid out how executives and architects should think about that second problem: four design principles, a layered stack with security running through every layer, and the team you need to carry use cases from definition to support.

It's a consultant's framework talk, high level by design. Read it as a map for planning conversations, not a build guide.

## Four principles for a stack that won't freeze

With new models arriving every week, Panda's first principle is **flexibility**: don't lock the architecture to one model or vendor. Then **scalability**, which in practice means the cloud and elastic hosting. Then **security and privacy**, and finally **monitoring** of every use case in production. None of these is novel, but the reason behind the first one is worth repeating: the model you pick this quarter is unlikely to be the one you run next year.

## The layers, bottom to top

His reference stack has the layers most enterprise teams will recognise:

1. **Infrastructure.** Compute, storage, network and provisioning, with GPUs for training and serving, moving from on-prem toward cloud and multi-cloud.
2. **Data management and engineering.** Ingestion, batch and change data capture, transformation, data quality, governance, and for generative AI, the vector database.
3. **Analytics platform.** Where models are built, trained, tested and served, including LLM selection among open and closed models and inference sized to the latency each use case needs.
4. **Modern software platform.** Real-time, event-driven microservices that embed AI into business processes, whether fintech, healthcare or pharma.
5. **Digital channels.** Mobile, web and wearables, the last especially relevant in healthcare.

Security cuts vertically through all of them, and he insists it be designed in from the start rather than added at the end.

## Choices that matter

For each building block, Panda lists the decision criteria. For LLMs and embeddings: capability fit (no single model covers every use case), security, ease of use and multilingual support. For vector databases, with Pinecone and Weaviate among his examples: latency, performance and scalability, flexibility, availability in your cloud, and cost. For the platform: compliance with your security norms and room for new use cases.

He also makes a point that deserves more airtime. Unstructured data is the fuel of large language models, yet for decades organisations gave it far less care than structured data. Documents sitting in inboxes and on laptops won't feed anything. Centralise them, label them, and build governed pipelines for extraction. His RAG walkthrough (chunk, embed, load into a vector database, embed the query the same way, retrieve the top few chunks, feed them to the model) is a basic version, and he calls it that.

## The team and the lifecycle

The closing section is the most practical for anyone staffing a programme. Scaling requires a delivery process that runs use case definition (with KPIs and the value you expect), discovery of the data needed, setup of infrastructure, model and vector store, development with proper UI/UX and a modular backend, deployment and monitoring, and maintenance. The roles span data engineers, data scientists, ML or LLM ops engineers, ML engineers, product owners and managers, SREs and UX developers. Note the SREs on that list; generative AI in production is still production.

## Who should watch

Architects and engineering managers who need a shared vocabulary with leadership before a generative AI programme starts. Practitioners already running several LLM services will find it familiar.

## Related Conf42 talks

- [Blueprint for the Cloud: Building a Future-Ready Data Strategy](https://www.conf42.com/Machine_Learning_2025_Raman_Kapoor_cloud_data_strategy) by Raman Kapoor (UK Research and Innovation) at Conf42 Machine Learning 2025.
- [Enterprise AI Implementation - Tech Stack, Use-cases and Success](https://www.conf42.com/Machine_Learning_2024_Tabraiz_Feham_enterprise_implementation_stack) by Tabraiz Feham (Aviatrix) at Conf42 Machine Learning 2024.

[Watch Meethun Panda's talk](https://www.conf42.com/Large_Language_Models_LLMs_2025_Meethun_Panda_strategy_data_transformation)

[Watch the talk on YouTube](https://youtu.be/QtjASbdAmAw).

## Watch the talk

[Digital & Data/AI Strategy and Transformation](https://www.conf42.com/Large_Language_Models_LLMs_2025_Meethun_Panda_strategy_data_transformation) at Conf42 Large Language Models (LLMs) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

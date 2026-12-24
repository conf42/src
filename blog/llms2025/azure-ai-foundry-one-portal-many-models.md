# Azure AI Foundry is the governance layer for picking LLMs

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/llms2025/azure-ai-foundry-one-portal-many-models

In short: Peter De Tender of Microsoft at Conf42 LLMs 2025 tours Azure AI Foundry hubs, projects, model catalog, playground, RAG on your data and content safety.

Most organisations don't run one model; Peter De Tender showed a survey slide where none of the respondents relied on a single LLM. At Conf42 Large Language Models 2025, De Tender, a Microsoft Technical Trainer presenting from Redmond, walked through Azure AI Foundry as the place to manage that sprawl: one portal and SDK where cloud admins set up governance once and developers pick from a catalog of well over a thousand models, OpenAI and otherwise.

This is a Microsoft product talk with long live demos in the Azure portal. If you already know Foundry it is a refresher; if you know Azure but not Foundry, it is a solid orientation.

## Hubs and projects split the cloud team from the developers

The governance model is the part most worth understanding. A hub sits at the top of the topology and holds the shared setup: identity and access, networking, encryption, compute, storage, quota and model access. Projects live inside a hub, and that is where developers work. Role-based access control comes prebuilt, from owner and contributor down to reader, AI developer and an inference deployment operator role.

De Tender's framing: the cloud team builds the hub and projects, and developers consume building blocks inside a project instead of each deploying a full architecture themselves. Connections extend that idea to resources like Key Vault, AI Search or OpenAI endpoints, so you grant a project access to a resource rather than giving every developer rights on the underlying Azure services. The usual Azure tenant, subscription and management-group governance still applies around all of it.

## The model catalog and the quota you forgot to check

In the demo he filters the catalog by vendor and by capability (chat completion, for instance) and finds OpenAI models alongside Microsoft's Phi, Mistral and Meta's Llama, with DeepSeek added only weeks before the recording. Deploying a model means picking a deployment type (global standard is pay per API call), a version and a tokens-per-minute limit. That limit draws from a per-region quota; in his subscription a GPT-4o deployment had 8,000 tokens per minute out of 450,000 available in the region. Running out of tokens is a very Azure way to discover your app got popular.

Each deployment comes with copy-paste starter code for Python or C#, and the Azure AI SDK covers the same ground from GitHub, Visual Studio and VS Code for people who would rather not live in a portal.

## The playground, system prompts and your own data

The chat playground is where you test a deployment. De Tender compares an older GPT-3.5 deployment with GPT-4 on a question about the UK Prime Minister to show that training cut-offs differ between models, then adds a system message that turns the assistant into a polite Azure trainer who declines questions about AWS and Google Cloud and offers a Belgian beer instead.

The RAG part is "add your data": point the playground at Azure Blob Storage, Cosmos DB, Elasticsearch, a website or uploaded files, choose an AI Search index and how often it refreshes, and the model answers from your content. One upload step failed live in the recording, which he handled with good grace.

## Content safety closes the loop

He ends with Microsoft's responsible AI commitments (your prompts and data aren't used to train the models) and Azure AI Content Safety, which filters hateful, sexual, violent and self-harm content with configurable thresholds, attachable per model deployment.

## Who should watch

Azure developers and cloud admins setting up an AI platform for several teams, especially the hub and project section. Anyone outside the Microsoft ecosystem can skim it for the governance pattern, which applies to any multi-team model platform.

## Related Conf42 talks

- [What if you could deploy Azure end-to-end scenarios while sleeping?](https://www.conf42.com/AI_Agents_2026_Peter_De_Tender_azure_deployment_automation) by Peter De Tender at Conf42 AI Agents 2026.
- [Exploring Copilot Capabilities](https://www.conf42.com/Prompt_Engineering_2024_Peter_De_Tender_copilot_capabilities_microsoft) by Peter De Tender at Conf42 Prompt Engineering 2024.
- [Responsible AI with Amazon Bedrock Guardrails](https://www.conf42.com/Machine_Learning_2025_Mohamed_Najaaf_guardrails_responsible_bedrock) by Mohamed Najaaf at Conf42 Machine Learning 2025, for the AWS take on the same safety problem.

[Watch Peter De Tender's talk](https://www.conf42.com/Large_Language_Models_LLMs_2025_Peter_De_Tender_azure_models_management).

[Watch the talk on YouTube](https://youtu.be/39HKmrC3AHI).

## Watch the talk

[Using Azure AI Foundry to manage all your Large Language Models](https://www.conf42.com/Large_Language_Models_LLMs_2025_Peter_De_Tender_azure_models_management) at Conf42 Large Language Models (LLMs) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

# A self-service GenAI platform where anyone ships a bot in five minutes

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/platform2024/genai-platform-in-five-minutes

In short: Murali Mallina (Softrams) at Conf42 Platform Engineering 2024 on a serverless GenAI platform for chatbots, agents, AI for BI and agent crews

If plain English is now a programming language, the platform's users stop being only developers. That is the premise of Murali Mallina's talk at Conf42 Platform Engineering 2024. Mallina, CTO of Softrams, a civic digital services firm working with US federal agencies, describes the serverless GenAI platform his team built so that anyone in the company, technical or not, can create a grounded chatbot in about five minutes and share it once it is good.

## Why build a platform at all?

Federal customers come with unusual constraints, and Softrams needed something it could deploy in its entirety into a customer's own environment. Mallina's goal was to get from experiment to production in days to weeks, where classic ML experiences used to take weeks to months.

The bigger reason is who is building now. "LLMs made this natural language as a new programming language," Murali Mallina said at Conf42 Platform Engineering 2024, so business teams can create assistants from instructions and their own documents. A platform is how you give them that without each one reinventing infrastructure, access control and guardrails, or leaking data.

## What can people build on it?

Softrams sorted the use cases into four groups, each with its own infrastructure, workflows and observability:

- **Chatbots**: answers grounded in a private knowledge base, loaded through connectors such as SharePoint or by uploading documents.
- **Agents**: chatbots that decide their own flow, call tools, APIs and functions, and can act for the user, such as creating a task or updating a status in Jira.
- **AI for BI**: business users ask questions of company data in natural language; an orchestrator picks the data sources, fetches and processes the data, and explains how it got the answer. Mallina says their fastest answers come back in about 30-35 seconds to three minutes, against days to weeks for the old request-to-analyst loop, with charts, reports and even slide decks as output.
- **Agent crews**: teams of self-organising agents with different roles for multi-step work such as reports, analysis, automated security testing or documentation.

## What is under the hood?

The first version is a single AWS CDK project: infrastructure, vector stores, orchestration, pipelines and access control, deployable into any AWS account. Versions for Azure, Google Cloud and on-premises Kubernetes followed. It connects to models on Amazon Bedrock, OpenAI, Azure OpenAI and Google Vertex, or to self-hosted models, on AWS through SageMaker.

His simplified architecture is short on purpose: a front end of your choice, Amazon Cognito with single sign-on, API Gateway, a vector database, data sources, and an orchestrator. The orchestrator, a container or set of microservices, is the crux: a plain chatbot calls Bedrock directly, a RAG bot fetches context first, and agents, AI for BI and crews all run their loops there. Everything stays inside the customer's security boundary.

## What did a year of running it teach them?

Education is the secret sauce, in his words. People are excited and scared at the same time, worried about leaking data or causing a security incident, so everyone, not only developers, gets training in prompting and threat modelling; his playbook lists a Week of AI. Experimentation comes next: private sandboxes, immediate feedback on cost, latency and retrieval quality per query, GitHub Copilot for engineers, and hackathons. Then the platform itself: application types, threat models, model validation, guardrails and generous observability.

His summary slide carries two warnings worth repeating: GenAI applications are naturally non-deterministic, and traditional testing strategies do not work on them. His advice is to "try to optimize your experiences for the non typical users first", the people who are not engineers, and to treat the platform as a product: MVP, user feedback, iterate.

## Who should watch

Platform teams asked to give everyone GenAI safely, particularly in regulated or government environments. You get a reference architecture and an operating playbook, not code.

## Related Conf42 talks

- Samuel Baruffi on [serverless apps with Amazon Bedrock](https://www.conf42.com/Platform_Engineering_2024_Samuel_Baruffi_aws_serverless_amazon_bedrock) at the same event.
- Ajay Chankramath on [AI-augmented platform engineering](https://www.conf42.com/Platform_Engineering_2024_Ajay_Chankramath_aiaugmented_platform_engineering).
- Mohamed Najaaf on [responsible AI guardrails with Bedrock](https://www.conf42.com/Machine_Learning_2025_Mohamed_Najaaf_guardrails_responsible_bedrock) at Conf42 Machine Learning 2025.

[Watch Murali Mallina's talk](https://www.conf42.com/Platform_Engineering_2024_Murali_Mallina_serverless_genai_platform)

[Watch the talk on YouTube](https://youtu.be/vHO72MZ7BxE).

## Watch the talk

[Building a Serverless GenAI Platform](https://www.conf42.com/Platform_Engineering_2024_Murali_Mallina_serverless_genai_platform) at Conf42 Platform Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

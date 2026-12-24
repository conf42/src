# AskDataAI, a chat interface to enterprise data with RBAC built in

Conf42 Blog, 2026-12-07. https://www.conf42.com/blog/devops2025/askdataai-natural-language-data-access

In short: Praveen Payili of Horizonsoft Solutions at Conf42 DevOps 2025 on AskDataAI, which pairs Qdrant hybrid search and GPT-4 agents with role-based data access.

Every company wants anyone to be able to ask the data a question, and every security team flinches at what "anyone" means. At Conf42 DevOps 2025, Praveen Payili, Senior Data Engineer at Horizonsoft Solutions, presented AskDataAI, an AI platform that answers natural-language data questions through context-aware agents, and spent as much time on role-based access and caching as on the model.

That balance is what makes the talk worth a look. Data democratisation without security is a breach with a chat window; security without usability is the status quo.

## The tension it is built around

Praveen opens on the conflict: teams need fast, accurate data to make decisions, and access is fragmented across tools, while every expansion of access widens the risk to sensitive information and compliance. AskDataAI's answer has three parts: a conversational interface for technical and non-technical users alike, agents specialised for different data contexts (an "ask finance" agent that only searches finance datasets, for instance), and enterprise access control underneath.

## The retrieval stack

The technical section is the meat:

- **Qdrant** as the vector search engine, with hybrid and multistage searches and JSON payload filtering through its query language, so each agent and team only searches the collections it should.
- **A hybrid search model** combining vector and traditional search, which Praveen credits with a 20% accuracy gain across agents.
- **Reciprocal rank fusion re-ranking** using signals like page popularity and certification status, which he says improved relevance by 40%. Certified, trusted tables float to the top; popular ones too.
- **GPT-4**, customised for their data contexts, with a reported 35% cut in query latency.
- **Semantic dataset collections** that group tables by relevance, popularity and certification, so any agent can suggest the right tables.

## The unglamorous engineering that makes it usable

The list of plumbing is long and real. A back-end chatbot service with a batch mode and gRPC integration, a backend-for-frontend layer for faster development, and integrations with Slack and Kafka; the Slack bot lets people ask in plain English where they already work. Logging was rebuilt to be thread-safe with user ID propagation, so every request is traceable to a person, which matters for both debugging and audits.

Cost and latency get attention too. Prompt and response caching, including an evaluated semantic cache, cut latency and LLM spend on repeat questions. A guardrail caps the chat history passed to the agent at eight conversation turns or the token limit, whichever comes first, which keeps prompts small and bills smaller. Automated evaluation is part of the loop, and the UI sits at more than 75% unit test coverage.

## Access control is the feature

The RBAC section is where the platform earns enterprise trust: granular permissions per application, dynamic role assignment based on user activity and context, audit logs and compliance reporting, and integration with external identity providers such as SAML. Praveen reports a 99% reduction in unauthorised access, alongside a 60% boost in data discovery efficiency, a 20% gain in query accuracy and 35% faster responses, for a system sized for more than 15,000 concurrent users.

## Lessons and next steps

His three lessons are crisp: balance is the key between access and security; context matters, because agents must understand enterprise-specific data to be accurate; and continuous improvement through model updates and feedback loops. He adds that intuitive UI and clear documentation drive adoption. Next on the roadmap: multimodal data (images, video, audio), more enterprise tool integrations, forecasting and trend analysis, and multiple languages.

## Who should watch

Data platform teams building a "chat with your warehouse" tool, and security engineers asked to approve one. The specific mix of hybrid search, rank fusion on trust signals and per-team collection filtering is a useful reference design.

## Related Conf42 talks

- [Laura Ham on building search with the Weaviate vector search engine](https://www.conf42.com/Machine_Learning_2022_Laura_Ham_build_search_application_vector_search_engine_weaviate).
- [Mallikarjun Bussa on secure data access](https://www.conf42.com/DevSecOps_2025_Mallikarjun_Bussa_data_access_secure) at Conf42 DevSecOps 2025.
- [Samuel Baruffi on enterprise chatbots with Amazon Bedrock](https://www.conf42.com/Machine_Learning_2025_Samuel_Baruffi_chatbots_bedrock_enterprise).

[Watch Praveen Payili's talk](https://www.conf42.com/DevOps_2025_Praveen_Payili_ai_data_enterprise)

[Watch the talk on YouTube](https://youtu.be/fuo_lGbejaM).

## Watch the talk

[AskDataAI: Democratizing Enterprise Data Access Through Context-Aware AI Agents](https://www.conf42.com/DevOps_2025_Praveen_Payili_ai_data_enterprise) at Conf42 DevOps 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

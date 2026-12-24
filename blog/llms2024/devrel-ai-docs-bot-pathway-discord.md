# AI speeds up DevRel, but the docs bot is the hard part

Conf42 Blog, 2026-12-15. https://www.conf42.com/blog/llms2024/devrel-ai-docs-bot-pathway-discord

In short: Bobur Umurzokov (Ataccama) at Conf42 LLMs 2024 on AI as a DevRel accelerator and a real-time RAG docs bot for Discord built with Pathway LLM App.

Developers would rather ask a question than read forty pages of docs, and LLMs finally let them. At Conf42 LLMs 2024, Bobur Umurzokov, Developer Advocate at Ataccama and an Apache Software Foundation committer, argues that AI will not replace developer relations; it speeds up what DevRel already does, starting with a docs bot that answers questions in Discord.

## Is AI a threat to DevRel?

His answer is no. He says AI "will be the accelerator of pre existing developer relations trends", and walks through where that shows up. He frames DevRel as the bridge between a company and its technical audience, with four equal pillars: developer marketing, enablement, advocacy and community. Its output is education (docs, tutorials, videos, guides), developer experience (API design, SDKs, sample code) and support.

AI already helps with most of that: inspecting APIs and code to speed up documentation, drafting code samples, answering simple support requests, and making knowledge searchable. He uses ChatGPT for short article descriptions, title variations and outlines, while still guiding and fact-checking it, and says that saves him at least a few hours. He predicts community copilots that summarise Discord and Slack channels.

He is equally clear about the limits. AI writing does poorly with personal experience and realistic examples, and keeps restating definitions instead of going deeper. A post on real-time data pipelines in Python still needs a human who has built one.

## Four apps in an afternoon each

To show how low the bar has become, he demos four small LLM apps he built himself: a question-answering tool over private documents in Dropbox (or OneDrive or Google Drive), a discount finder on real-time Amazon APIs, an alerting app that flags changes in documents or campaign metrics, and an extractor that turns unstructured PDFs into PostgreSQL tables and translates user questions into SQL. Each took him one or two hours.

## The docs bot

The centrepiece is an ask-the-docs bot in the Pathway community's Discord server. Developers ask a question in chat and get an answer, with code samples, drawn from the documentation instead of parsing pages or pinging the DevRel team.

He explains the standard RAG architecture first. Ingest docs from files, APIs or databases, chunk them, compute embeddings, store them in a vector database. At query time, embed the question, find the nearest chunks and hand them to the model with the prompt. The problem is the stack: he lists the vector stores, caches, LLM frameworks and API servers a team has to learn before shipping a bot.

The alternative he worked on with the Pathway team is LLM App, an open source Python framework on top of Pathway's batch and streaming engine. It connects to structured, unstructured, semi-structured and live sources (Kafka, Redpanda, Slack, PDFs, PowerPoint), indexes documents in real time without a separate vector database, and can run against OpenAI or a self-hosted model, so private context never has to leave the building. Chunking, embedding and indexing are managed by the framework, so the Discord bot itself is a short piece of code.

## Why isn't it production ready yet?

He closes the demo with the hard parts: the ambiguity of natural language, hallucinations, cost and latency (with no SLA on OpenAI response times), backward and forward compatibility, security, and offline evaluation, which is hard to do when the model gives a different answer on every request. In his words, "it's easy to provide some examples", and production is another matter.

His takeaways: AI is an accelerant for DevRel rather than a disruptor, it is a double-edged sword, and it will create a new class of creators who can do engineering work through low-code and AI tools.

## Who should watch

Developer advocates and docs teams deciding where AI fits in their work, and anyone who wants a quick tour of a RAG bot over documentation. It is an introduction; retrieval quality gets little airtime.

## Related Conf42 talks

- Olivier Ruas on [forgetting incorrect data in real time in LLM apps](https://www.conf42.com/Large_Language_Models_LLMs_2024_Olivier_Ruas_llm_app_forgetting), also at Conf42 LLMs 2024.
- Zain Hasan on [building chatbots with advanced RAG techniques](https://www.conf42.com/Large_Language_Models_LLMs_2024_Zain_Hasan_chatbots_retrievalaugmented_building).
- Yelyzaveta Didenko on [how AI changed content creation for technical founders](https://www.conf42.com/Large_Language_Models_LLMs_2025_Yelyzaveta_Didenko_content_creation_founders).

[Watch Bobur Umurzokov's talk](https://www.conf42.com/Large_Language_Models_LLMs_2024_Bobur_Umurzokov_developer_learning_product)

[Watch the talk on YouTube](https://youtu.be/wDDhnQlM35A).

## Watch the talk

[LLM for better developer learning of your product](https://www.conf42.com/Large_Language_Models_LLMs_2024_Bobur_Umurzokov_developer_learning_product) at Conf42 Large Language Models (LLMs) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

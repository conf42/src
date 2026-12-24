# From a folder of PDFs to a cited chatbot with Azure Prompt Flow

Conf42 Blog, 2026-12-09. https://www.conf42.com/blog/prompt2024/azure-prompt-flow-pdfs-to-chatbot

In short: Konstantinos Passadis (EPAM) at Conf42 Prompt Engineering 2024 on a no-code RAG chatbot with Azure AI Studio, AI Search, Prompt Flow and a Flask web app.

Most chat-with-your-documents tutorials start with a vector database install. At Conf42 Prompt Engineering 2024, [Konstantinos Passadis](https://www.conf42.com/Prompt_Engineering_2024_Konstantinos_Passadis_azure_promptflow_chatbot), Cloud Solutions Architect at EPAM and a Microsoft Azure MVP, built one entirely through Azure's portals: upload PDFs, let Azure AI Search vectorise them, clone a Prompt Flow template, deploy it as an endpoint and paste the generated client code into a small Flask app, which answers with citations to the source PDF.

It's a beginner-friendly workshop and he says so. One note: the abstract mentions Cosmos DB, Hugging Face and React, but the demo uses Azure AI Search, Azure OpenAI and Flask.

## What do you need before you start?

An Azure subscription (the free trial gives around $200 of credit for 30 days), Azure AI Search at the Basic tier for the vector index, Azure OpenAI with a chat model and an embeddings deployment, App Service to host the web app, and VS Code or any IDE.

Creating an Azure AI Hub in AI Studio (ai.azure.com) provisions most of the rest for you: storage, Key Vault for secrets, a container registry (every deployed flow becomes a container) and a machine learning workspace. Projects live under the hub, so one hub can hold separate prompt-flow and chat-completion projects with shared networking and IAM.

## How does the data get in?

His dataset is a set of one- or two-page PDFs explaining Microsoft licensing options, Windows 10 and Office 2019 among them. In AI Studio you create a new index, upload the files, point it at the AI Search service and the OpenAI embeddings connection, and leave the compute on auto-select. The job, which runs in the machine learning workspace (ml.azure.com), cracks the documents, chunks them, generates embeddings and registers the vector index.

## What's inside the flow?

He clones the "Q&A on your data" template rather than starting from scratch, and the graph is already wired: inputs, a lookup step against the registered index (hybrid vector plus keyword search, default top-k), prompt generation, and an LLM step. Each node carries an activate config, a condition that decides whether it runs; the template needs all of them, so he leaves those alone.

The system message does the grounding work: answer only from the given context, be as precise as possible, and add a citation after each sentence. Prompt Flow lets you keep variants of that node (he shows three) for testing different system prompts side by side. He runs the flow with GPT-4 on a serverless compute session and gets a licensing answer for Windows 10 with links to the source PDFs.

## How does it become a web app?

Deploy creates a managed online endpoint with key-based authentication on a VM you size yourself (he picked a 10-core one and a single instance) and routes 100% of traffic to the deployment, though you can split traffic between flows to send a slice of users to a test version. The endpoint's identity comes with five roles assigned for you: writing to the workspace, reading secrets, reading storage, pulling the image from the registry and logging to storage. Autoscale rules can add instances on load, for example when traffic stays at 85% for five minutes.

The Consume tab hands you client snippets in C#, Python and JavaScript. He drops the Python one into a Flask app, moves the API key and endpoint into App Service environment variables instead of code, and deploys from VS Code.

## What will bite you?

Quotas. Free and trial subscriptions cap things like CPUs per region, and experiments pile up resources fast. "So when you are experimenting, remember to delete everything after you finished your experiments," Konstantinos Passadis said at Conf42 Prompt Engineering 2024. Stopping an idle web app also saves money, since you pay mostly for storage; the trade-off, visible in the demo, is a slow first response after it restarts.

## Who should watch

Developers and cloud engineers new to RAG who want to see the whole Azure path once, end to end, with the portal clicks shown. If you already run retrieval pipelines in code, this is a tour of the managed route rather than new technique; his code is on his GitHub and blog.

## Related Conf42 talks

- [Veliswa Boya](https://www.conf42.com/Machine_Learning_2025_Veliswa_Boya_rag_embeddings_vector) on RAG, embeddings and vector search at Conf42 Machine Learning 2025.
- [Ofer Mendelevitch](https://www.conf42.com/Large_Language_Models_LLMs_2024_Ofer_Mendelevitch_rag_measuring_hallucinations) on measuring hallucinations in RAG at Conf42 LLMs 2024.
- [Tim Spann](https://www.conf42.com/Prompt_Engineering_2024_Tim_Spann_codeless_ai_automation) of Zilliz on codeless generative AI pipelines with Apache NiFi, from the same event.

[Watch the talk on YouTube](https://youtu.be/VxTS8dnDh3Q).

## Watch the talk

[Azure AI Prompt Flow, Vectors & Embeddings: End-to-End Chatbot Web App with Your Own Data](https://www.conf42.com/Prompt_Engineering_2024_Konstantinos_Passadis_azure_promptflow_chatbot) at Conf42 Prompt Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

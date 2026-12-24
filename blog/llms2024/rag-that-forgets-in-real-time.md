# An LLM cannot forget, but its RAG index can, in seconds

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/llms2024/rag-that-forgets-in-real-time

In short: Olivier Ruas (Pathway) at Conf42 Large Language Models (LLMs) 2024 on real-time vector indexes that make a RAG chatbot forget deleted documents

Delete a confidential PDF from the folder and the chatbot stops quoting it on the very next question, with no nightly reindex. At Conf42 Large Language Models (LLMs) 2024, Olivier Ruas, R&D Engineer at Pathway, argued that the answer to models that cannot unlearn is not more fine-tuning but a retrieval index that reacts to every insert and every deletion as it happens.

It is a short, focused talk: the problem, why fine-tuning does not solve it, and a live demo of a RAG pipeline built with Pathway, the company's Python data-processing framework.

## Two things LLMs are bad at

Ruas starts with the familiar gap: models only know what they were trained on, so they cannot answer about events after their cut-off or about your non-public documents. The second problem gets less attention. What a model learned stays learned. If the training data held something outdated (his example is Pluto's status, which keeps changing), deliberate misinformation, copyrighted text or personal data, the model has no way to drop it, and it treats the last version it saw as the truth.

## Why fine-tuning is the wrong tool for this

Fine-tuning continues training a pre-trained model on your data. It is batch training, so you need all the data at once in a suitable schema, and preprocessing can be costly. More importantly, the result is still an LLM, so it still cannot forget. When a document changes, you start again from the base model. That makes fine-tuning unsuited to data that changes in real time.

Prompt engineering, putting the latest Pluto articles straight into the question, works but is tedious by hand. RAG automates it: embed the query, find the most similar documents in a vector index, and build the prompt from them. And the context can be forgotten: remove a document from the index and it no longer shows up in any answer.

## Reactivity is the requirement

The catch is how fast the index follows your data. If a document must be removed for legal reasons, a system that reflects the removal a month later invites lawsuits. Batch reindexing every hour or every 20 minutes leaves windows where answers are inconsistent with the source. "As we say, garbage in, garbage out, so you need to update your index as soon as possible," Olivier Ruas said at Conf42 Large Language Models (LLMs) 2024. His one-line version: reactivity is key. His prescription is an event-driven, real-time vector index that indexes documents when they arrive and drops them when they are deleted.

## The demo

The pipeline is pure Python on Pathway, which wraps a scalable engine underneath and handles the calls to the OpenAI API for both embeddings and chat completion. The model choice is not fixed; he notes Meta or Mistral models, or a self-hosted one, would work the same way. The code reads like a recipe: a connector watches a folder of PDFs (Pathway also has connectors for Kafka topics, Google Drive and SharePoint), you configure the embedder, the chat model and the splitter, initialise a vector store over the documents, expose a REST endpoint for queries, retrieve the most similar document per query (one in the demo, 10 to 30 in real use), build the prompt and return the completion.

The folder holds two documents, one of them Alphabet's financial report. Asked for Alphabet's 2022 revenue in millions of dollars, the bot answers with the figure he then checks against the report's revenue page. He deletes the file. Asked again, the bot says it has no information. Nothing was restarted.

## Who should watch

Teams running RAG over documents that change or must be removable on request: legal, compliance, HR and anyone handling personal data. It is also a tidy argument to bring to the meeting where someone proposes fine-tuning to fix stale answers. It is a vendor talk in the sense that the demo uses Pathway, but the reasoning applies to any index.

## Related Conf42 talks

- Tim Spann on [adding generative AI to real-time streaming pipelines](https://www.conf42.com/Large_Language_Models_LLMs_2024_Tim_Spann_generative_ai_streaming) at the same event.
- Bobur Umurzokov on [real-time data for generative feedback loops](https://www.conf42.com/Prompt_Engineering_2024_Bobur_Umurzokov_realtime_data_automation) at Conf42 Prompt Engineering 2024.
- Ofer Mendelevitch on [measuring hallucinations in RAG](https://www.conf42.com/Large_Language_Models_LLMs_2024_Ofer_Mendelevitch_rag_measuring_hallucinations), also at Conf42 Large Language Models (LLMs) 2024.

[Watch Olivier Ruas's talk](https://www.conf42.com/Large_Language_Models_LLMs_2024_Olivier_Ruas_llm_app_forgetting)

[Watch the talk on YouTube](https://youtu.be/K6oQ6v3pgZk).

## Watch the talk

[Make your LLM app sane again: Forgetting incorrect data in real time](https://www.conf42.com/Large_Language_Models_LLMs_2024_Olivier_Ruas_llm_app_forgetting) at Conf42 Large Language Models (LLMs) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

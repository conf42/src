# Business chatbots, where vector search alone falls short

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/llms2024/business-chatbots-magic-does-not-exist

In short: Marcin Szymaniuk (TantusData) at Conf42 Large Language Models (LLMs) 2024 on RAG, hallucination checks, LLM costs and privacy in business chatbots

Embed four holiday-rental descriptions and they land right next to each other in vector space, nowhere near the word banana and of no help telling a cheap Cornwall cottage from a pricey London flat. At Conf42 Large Language Models (LLMs) 2024, Marcin Szymaniuk, CEO of TantusData, drew on several client chatbot projects to list what goes wrong when you integrate an LLM chat into a business, from retrieval to hallucinations, cost and licences.

The talk is deliberately tool-agnostic (he warns that some libraries will have died by the time you watch it) and leans on lessons rather than a product pitch.

## Why naive vector search disappoints

His running example is a travel assistant on a vacation rental site: "I need an apartment with elevator in London." The textbook answer is to embed the listings, embed the query, and hope the listing that mentions an elevator wins. In practice, listings are long, similar in wording, and general-purpose embeddings are good at general language, not your domain. "But magic does not exist," Marcin Szymaniuk said at Conf42 Large Language Models (LLMs) 2024. You may need fine-tuned embeddings, and you will certainly need to split documents, because embedding models accept limited input and longer is not automatically better.

## The secret ingredients

His list of what actually moves quality:

- **Splitting with care**: chunk size (very big chunks lose information in a fixed-size vector) and context, so a PDF chunk keeps track of which chapter or section it came from, as part of the chunk or its metadata.
- **Self-query retrieval**: LangChain's self-query retriever turns a question into a structured query over attributes you define, such as price or offer name, when chunks are too similar to rank by vector distance alone.
- **Better sources than PDF**: sometimes the fix is a better parser; sometimes the same data exists somewhere structured.
- **Hybrid search and other sources**: Elasticsearch or an internal search API is a fine retriever, most vector databases also do BM25 keyword search, and backend databases, data lakes, warehouses and external APIs can all feed the chat.
- **Re-ranking**: query aggressively across all of them, then re-rank and keep the most promising candidates.
- **Preprocessing with an LLM**: if users ask about elevators but your metadata has no elevator field, batch the descriptions through an LLM, extract the attribute, and store it. Classification is something LLMs do well out of the box.

## Checking for hallucinations costs something

Relevant context still does not guarantee a correct answer. His demo uses NVIDIA's NeMo Guardrails with an older OpenAI model. When did the Roman Empire collapse passes. How many goals were scored in a given season of Poland's Ekstraklasa gets flagged: the tool asks the same question three times, gets three different answers, then asks the model whether the first answer agrees with the other two. It does not. The catch, as he puts it, is that there is no free lunch: extra API calls cost money and latency, and false positives happen.

His broader conclusion is that you are partly back to square one. "Tools like llms are impressive, but you still have to do your homework." Data quality and careful engineering remain the job. Tools like NeMo Guardrails, MemGPT and Weaviate help but are young and change fast; he shows LangChain's commit history as evidence. So test retrieval, which is deterministic and under your control; test LLM behaviour where you can, knowing that temperature zero does not make the output deterministic; and collect data from real users from day one.

## Privacy, licences and the price list

Every call sends your data to a provider. If that is not allowed, you need a private LLM, a private embedding model and a private vector database, which is manageable but adds a lot to maintain. Read the licence: open source does not always let you use the model's outputs to train another model.

On cost, his slide is a useful snapshot from the time: GPT-3.5 at $0.5 per million input tokens and $1.5 per million output, GPT-4 at $30 and $60, Claude 3 Opus at $15 and $75, and Gemini at $0.125 and $0.375 per million characters. Tokenizers differ, so the same text costs a different number of tokens per model. Self-hosting turns per-request cost into hardware plus maintenance divided by traffic, which at low traffic is painful. Open-source models were behind commercial ones, so start with RAG before fine-tuning, and when you do tune, know that P-Tuning, LoRA, IA3 and SFT differ in data needs and latency. Keep the business goal in view: most teams are not research labs.

## Who should watch

Engineers about to build their first customer-facing RAG chatbot, and the product owner who has to approve its budget. It is a checklist talk, and a good one.

## Related Conf42 talks

- Zain Hasan on [advanced RAG techniques](https://www.conf42.com/Large_Language_Models_LLMs_2024_Zain_Hasan_chatbots_retrievalaugmented_building), with hybrid search, autocut and re-ranking in Weaviate.
- Ofer Mendelevitch on [measuring hallucinations in RAG](https://www.conf42.com/Large_Language_Models_LLMs_2024_Ofer_Mendelevitch_rag_measuring_hallucinations) at the same event.
- Abigail Haddad on [automated evaluation for RAG chatbots](https://www.conf42.com/Large_Language_Models_LLMs_2024_Abigail_Haddad_automated_evaluation_chatbot), also at Conf42 Large Language Models (LLMs) 2024.

[Watch Marcin Szymaniuk's talk](https://www.conf42.com/Large_Language_Models_LLMs_2024_Marcin_Szymaniuk_ai_chats_business)

[Watch the talk on YouTube](https://youtu.be/kmVB_-NmEkw).

## Watch the talk

[AI Chats: What Nobody Told You - The Conundrums of Business Integration](https://www.conf42.com/Large_Language_Models_LLMs_2024_Marcin_Szymaniuk_ai_chats_business) at Conf42 Large Language Models (LLMs) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

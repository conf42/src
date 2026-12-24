# Building a RAG super-doctor, four upgrades past naive retrieval

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/llms2024/rag-super-doctor-advanced-techniques

In short: Zain Hasan (Weaviate) at Conf42 Large Language Models (LLMs) 2024 on query rewriting, hybrid search, autocut and re-ranking for RAG chatbots

A doctor sees about 100,000 patients in a career; a retrieval system can read 167,000 case reports before you finish describing your shoulder pain. At Conf42 Large Language Models (LLMs) 2024, Zain Hasan, Senior Developer Advocate at Weaviate, used an AI diagnostic assistant he calls a super-doctor to walk through a full RAG stack and four techniques that make its retrieval good enough to trust: query rewriting, hybrid search, autocut and re-ranking.

The medical framing is a teaching device, not a clinical product, and the stack is entirely open source. The techniques transfer to any chatbot over a large document collection.

## What the assistant has to do

Hasan sets five requirements. Access to more patient cases than any doctor sees. Search over them, because no model can reason over hundreds of thousands of cases at once, so it needs the top five or ten. Citations for every proposed diagnosis, since an unexplainable system will not be used in medicine. Reasoning over technical medical text. And all of it in real time, within seconds of the patient finishing.

Pasting symptoms into a chat model is the baseline. A model fine-tuned on medical data does better, and so does good prompting. RAG does better still and adds the citations: retrieve similar cases and articles, hand them to the model with the new patient, and let it propose diagnoses grounded in the sources it read.

## The open-source stack

- **Data**: the open PMC-Patients dataset, 167,000 patient summaries extracted from case reports in PubMed Central, plus 1.4 million PubMed article abstracts.
- **Vector database**: Weaviate, storing a vector per case and article and returning the most similar ones to a query such as "My left shoulder hurts and I have numbness in my thumb and index finger."
- **Embeddings**: MedCPT, with a query encoder for short patient descriptions and an article encoder for long abstracts and case histories.
- **LLM**: he used ChatGPT and GPT-4 in his experiments, and offers Meditron-70B as the open alternative. It is Llama 2 70B further trained on 48.1 billion tokens of medical text and then supervised fine-tuned, and it outperforms Llama 2 70B and GPT-3.5 on medical reasoning tasks.

## Four upgrades

**Query rewriting.** We are bad at writing queries and at writing prompts, so let a model do both. A language model rewrites the patient's sentence into something like "Pain left shoulder. Numbness thumb. Numbness index finger.", which reads worse to a human and retrieves better. DSPy, also open source, searches iteratively for the prompt that gets the best diagnoses out of the LLM.

**Hybrid search.** Medicine is full of exact terms (disease names, drugs, compounds) where semantic similarity is the wrong tool and a keyword match is enough. Run vector search and keyword search together and merge the results. In Weaviate it is one changed line.

**Autocut.** Results come back with similarity scores. If the top four are close together and the fifth and sixth sit after a big jump, drop the tail before it reaches the model. Fewer irrelevant cases mean less confusion and less hallucination. Also one line.

**Re-ranking.** Over-fetch, say 20 to 40 candidates, then let a heavier model compare each one with the patient description and reorder them. The new scores are more reliable because a more powerful model produced them, and only the top five or six go to the LLM. One more line in Weaviate.

## Fast enough for the consulting room

The vector search takes milliseconds and the generation maybe half a second to a second, so the whole loop runs while the patient is still in the room. The doctor forms a view, the assistant proposes diagnoses with citations, and the two together are better informed than either. "Everything that I've talked about in this entire talk is open source," Zain Hasan said at Conf42 Large Language Models (LLMs) 2024, from the language model and vector database to the re-ranker and autocut.

## Who should watch

Engineers whose RAG prototype works on the demo questions and falls apart on real ones. The four techniques are in rough order of effort, and three of them are single-line changes if your vector database supports them. Domain-specific teams (legal, finance, science) will recognise the hybrid search argument.

## Related Conf42 talks

- Zain Hasan's earlier [introduction to vector databases](https://www.conf42.com/Machine_Learning_2023_Zain_Hasan_vector_databases) at Conf42 Machine Learning 2023.
- Marcin Szymaniuk on [what nobody tells you about business chatbots](https://www.conf42.com/Large_Language_Models_LLMs_2024_Marcin_Szymaniuk_ai_chats_business), with hybrid search and re-ranking from client projects, at the same event.
- Maximilian Schattauer on [LLM-driven pairwise document ranking](https://www.conf42.com/Prompt_Engineering_2025_Maximilian_Schattauer_retrievers_documents_ranking) at Conf42 Prompt Engineering 2025.

[Watch Zain Hasan's talk](https://www.conf42.com/Large_Language_Models_LLMs_2024_Zain_Hasan_chatbots_retrievalaugmented_building)

[Watch the talk on YouTube](https://youtu.be/rCFcZDs4V14).

## Watch the talk

[Building Chatbots with Advanced Retrieval-Augmented Generation Techniques](https://www.conf42.com/Large_Language_Models_LLMs_2024_Zain_Hasan_chatbots_retrievalaugmented_building) at Conf42 Large Language Models (LLMs) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

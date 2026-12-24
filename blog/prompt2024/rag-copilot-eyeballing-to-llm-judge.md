# A RAG copilot's road to production starts with eyeballing and an eval set

Conf42 Blog, 2026-12-09. https://www.conf42.com/blog/prompt2024/rag-copilot-eyeballing-to-llm-judge

In short: Chaitanya Pathak (LEAPS by Analyttica) at Conf42 Prompt Engineering 2024 on taking a RAG copilot from POC to production with metrics-driven development

Every RAG proof of concept is evaluated the same way: someone reads the answers and nods. Chaitanya Pathak, Chief Product and Technology Officer at LEAPS by Analyttica, told Conf42 Prompt Engineering 2024 how his team turned that habit into an asset. They used the eyeballing phase to start a human-labelled gold-standard dataset, moved to supervised, reference-based evaluation, and only then started on LLM-as-a-judge. The rest of the talk is a tour of the retrieval choices that survived a year in production.

A note on scope: the abstract promises fine-tuning versus RAG with LLaMA 2 and GPT-4. The talk itself is a case study of one RAG system, with fine-tuning as one component of it.

## What is being built?

LEAPS is a low-code, no-code data science platform for non-technical users, covering pre-modelling, modelling, deployment and serving. The system in the talk is its copilot, a RAG-based inference engine made of a parent pipeline that orchestrates several child pipelines. It answers three umbrella questions: what can I do next (a recommendation engine), what else can I do (a scenarios engine that agrees on intent with the user, then builds the scenario in the backend), and do it for me (a processing engine that generates models, pre-processing steps, charts and dashboards from a few inputs).

## How do you evaluate a RAG system you can't eyeball forever?

Pathak calls their approach metrics-driven development, and the evaluation work "takes a lot of our time". It rests on three pillars:

- **Approach:** reference-based, so everything depends on ground truth, which needs gold-standard eval data labelled and annotated by humans.
- **Scope:** end to end, plus component-level metrics for retrieval and generation. Retrieval is scored with F1 (a balance of precision and recall); generation with faithfulness and answer relevancy, using the Ragas framework.
- **Design considerations:** how many components are non-deterministic (two use LLMs), how many conversation turns are allowed (they moved from single-turn to bounded multi-turn), and which prompt flows each ability needs.

The journey went in three stages. Chaitanya Pathak said at Conf42 Prompt Engineering 2024 that throughout the POC "all that the teams were doing was eyeballing", but the analytics team collected those query, context and response triples into eval data from day one, topped up with synthetic generators. That fed structured supervised evaluation, and now an early move to LLM-as-a-judge, which he warns needs sophisticated prompt engineering of its own.

## Which retrieval choices held up?

On data preprocessing, they compared fixed-size, content-based and semantic chunking and settled on semantic, while noting a hybrid strategy can win for other data. Sparse retrieval (TF-IDF and BM25) served them well until vocabulary mismatch started to bite, so dense retrievers are the next POC. Metadata was there from day one: on documents, chunks and prompt versions, but also on the user's business context, captured as an organisational business map and KPIs, which drives routing across three databases (product docs, user history, business context).

Query enhancement arrived once conversations loosened up: LLM-based query decomposition with chain-of-thought prompting, and HyDE to generate hypothetical documents for chunk classification. Every added layer is weighed against latency, which is why DevOps sits in the RAG work. The product runs on AWS, sometimes behind customer firewalls, so concurrency and cost shape the architecture.

For retrieval and re-ranking: filtered vector search since day one, cross-encoders over bi-encoders (they use Cohere's reranker; the bi-encoders are being phased out), hierarchical indexing with parent and child nodes, and corrective RAG (CRAG) in POC as a lightweight retriever that scores its own retrieved documents. Fine-tuning is standard for each LLM component, on synthetic data where real data is missing.

## Where does prompt engineering fit in RAG?

His takeaway: a simple RAG uses prompts only for augmentation, but every component you hand to an LLM needs its own carefully engineered prompt. In his words, "sophisticated prompt engineering is absolutely bedrock" once LLMs spread through the pipeline. Next on the list: a modular RAG architecture with dockerised microservices to support subscription pricing, end-to-end prompt versioning (an open problem for them), unit tests with Promptfoo, and agentic tools in the orchestrator, which today runs on custom rules.

## Who should watch

Teams with a RAG demo that works and a production date that worries them. It's a dense checklist delivered at speed, light on numbers but heavy on what one team actually chose and why.

## Related Conf42 talks

- Ofer Mendelevitch on [measuring hallucinations in RAG](https://www.conf42.com/Large_Language_Models_LLMs_2024_Ofer_Mendelevitch_rag_measuring_hallucinations) at Conf42 Large Language Models 2024.
- Srinivas Chennupati on [production-ready RAG systems](https://www.conf42.com/Platform_Engineering_2025_Srinivas_Chennupati_knowledge_rag_strategies) at Conf42 Platform Engineering 2025.
- Varun Joshi on [why metadata is the missing piece of RAG](https://www.conf42.com/Large_Language_Models_LLMs_2026_Varun_Joshi_rag_metadata) at Conf42 Large Language Models 2026.

[Watch Chaitanya Pathak's talk](https://www.conf42.com/Prompt_Engineering_2024_Chaitanya_Pathak_largemodels_proof_production)

[Watch the talk on YouTube](https://youtu.be/0Ou_92y8ESE).

## Watch the talk

[From Proof of Concept to Production: Practical Strategies for Implementing Domain-Specific LLMs](https://www.conf42.com/Prompt_Engineering_2024_Chaitanya_Pathak_largemodels_proof_production) at Conf42 Prompt Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

# Grounding a chat model in your documents with embeddings

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/sre2025/embeddings-semantic-search-rag-chat

In short: Pushpalatha KR of HP at Conf42 SRE 2025 on a retrieval approach that embeds uploaded documents, searches them semantically and feeds context to a chat model.

A general-purpose chat model knows a lot about the world and nothing about your documents. At Conf42 Site Reliability Engineering (SRE) 2025, Pushpalatha KR, Senior Software Engineer at HP, showed a retrieval approach that closes that gap: encode the user's documents and questions as high-dimensional embeddings, use semantic search to find the relevant passages, and put them in the prompt for a chat completion model.

This is a short talk, a few minutes long, and an introduction to the retrieval-augmented generation (RAG) pattern with a small demo. If you already run a RAG pipeline in production, you know this ground; if you are explaining the idea to a colleague, it is a compact walkthrough.

## The problem: lots of documents, no context

Her starting point is information overload. Reviewing and analysing large volumes of unstructured documents is slow, and generic models answer without the domain knowledge or context the business needs. She also argues that classic NLP models, such as sentiment analysis, are less accurate when the task depends on understanding context.

## The pipeline

The solution architecture is the standard RAG flow, described step by step:

1. A user uploads a document, which is converted to text.
2. A text embedding model turns that text into vectors, stored in a vector database.
3. When a new prompt arrives, it is embedded the same way and a similarity search pulls the closest passages.
4. A similarity threshold filters what counts as relevant context.
5. The chosen passages go into the prompt, and the chat completion model returns a domain-grounded answer.

She adds that fine-tuning can improve results further when large amounts of domain material are available up front, and that analysing sentiment and context in the uploaded content helps the responses fit the circumstances, not just the facts.

## The demo

The demo is a simple web app: upload a document (she uses a school English or science textbook), see its contents, then ask questions about it in a chat panel. Answers come back grounded in the uploaded material rather than the model's general knowledge. It is a modest demo, but it makes the moving parts concrete, which is what a first look at RAG needs.

## What the talk leaves for later

Since it is brief, several production questions are out of scope: chunking strategy, how the threshold is tuned, which embedding model and vector store were used, and how answer quality is evaluated. Those are the next things to look up before building your own.

## Who should watch

Developers and SREs who keep hearing about embeddings and vector search and want the shortest possible explanation of how the pieces connect. Anyone already debugging retrieval quality should go straight to the related talks below.

## Related Conf42 talks

- [Veliswa Boya on vector embeddings and RAG, demystified](https://www.conf42.com/Machine_Learning_2025_Veliswa_Boya_rag_embeddings_vector), a fuller beginner-friendly explanation.
- [Zain Hasan on building chatbots with advanced RAG techniques](https://www.conf42.com/Large_Language_Models_LLMs_2024_Zain_Hasan_chatbots_retrievalaugmented_building).
- [Ofer Mendelevitch on measuring hallucinations in RAG](https://www.conf42.com/Large_Language_Models_LLMs_2024_Ofer_Mendelevitch_rag_measuring_hallucinations), for when the demo works and you need to know how well.

[Watch Pushpalatha KR's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Pushpalatha_KR_contextual_understanding_response)

[Watch the talk on YouTube](https://youtu.be/IwsHE-L93D4).

## Watch the talk

[Contextual understanding and response generation with high-dimensional embeddings using Generative Artificial Intelligence](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Pushpalatha_KR_contextual_understanding_response) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

# Six AWS vector stores and one API call for RAG

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/llms2024/bedrock-knowledge-bases-rag-in-one-call

In short: Samuel Baruffi (AWS) at Conf42 Large Language Models (LLMs) 2024 on choosing an AWS vector store and letting Bedrock knowledge bases run the RAG loop

Ask Claude Instant how many features AWS launched in 2022 and it says it does not know. Point the same question at four Amazon shareholder letters through a Bedrock knowledge base and it answers over 3,300, with a citation. At Conf42 Large Language Models (LLMs) 2024, Samuel Baruffi, Principal Solutions Architect at AWS, used that demo to close a tour of the vector databases AWS offers and the managed service that wires them into retrieval-augmented generation.

This is an AWS talk about AWS services, and it says so. Its value is the side-by-side of six vector options, which is hard to find in one place, and a demo that shows what a managed RAG pipeline actually stores.

## What RAG is fixing

Baruffi lists four limitations of LLMs: limited contextual understanding, no domain-specific knowledge (your private documentation was never in the training set), weak explainability, and confident inaccuracy, which is the polite name for hallucination. Embeddings are the bridge. An embedding model turns a chunk of text into an array of floats that carries its meaning; you chunk documents (embedding models have input limits), store dense or sparse vectors, retrieve the nearest ones with k-NN or approximate search at query time, and hand the text back to the model as context.

## Pick the vector store you already run

His guidance is to pick the database your team already knows, not a new one:

- **Aurora PostgreSQL and RDS for PostgreSQL with pgvector**: for existing Postgres users or anyone who prefers relational. No driver changes, ACID and point-in-time recovery stay, HNSW and IVFFlat indexes, L2, inner product and cosine distance. Over a billion vectors and up to 16,000 dimensions (2,000 indexed).
- **Amazon OpenSearch Service and OpenSearch Serverless**: for NoSQL and hybrid search, keyword and vector in one query. The k-NN plugin, configurable recall, over a billion vectors, a Neural Search plugin that calls the embedding model for you, and zero-ETL from DynamoDB.
- **Amazon DocumentDB**: for teams on DocumentDB or the MongoDB API with JSON-heavy data.
- **Amazon MemoryDB for Redis**: vector search in preview at recording time, up to 32,000 dimensions, for chatbots that need single-digit millisecond latency.
- **Amazon Neptune Analytics**: vectors inside graph traversals and graph neural network use cases, up to 65,000 dimensions.

## Bedrock does the plumbing

Amazon Bedrock is the managed, pay-per-token way to call foundation models; as of 30 March 2024 he counted seven providers: AI21 Labs, Amazon, Anthropic, Cohere, Meta, Mistral and Stability AI, covering text, embeddings and image generation. Bedrock does not use your data to train those models. Knowledge Bases for Amazon Bedrock is the part he wants you to remember. "It can be very cumbersome to build this completely rag solution," Samuel Baruffi said at Conf42 Large Language Models (LLMs) 2024, so the service does ingestion and retrieval for you. You drop files in S3, choose an embedding model and a vector store (at the time: OpenSearch Serverless, Aurora, Pinecone and Redis Enterprise Cloud, with MongoDB coming), sync, and query. A single RetrieveAndGenerate API call does the retrieval, adds the chunks to the prompt, calls the model you selected and returns the answer with citations. A retrieve-only mode gives you just the chunks.

## The demo, and what is inside the index

The demo is worth watching for one detail. After the plain model fails the question, Baruffi opens the OpenSearch Serverless dashboard and shows what Bedrock wrote: one document per chunk, with an id, a sequence number for where the chunk sat in the source file, the Titan embedding vector, and the raw text in a separate field ready for hybrid search. Then the knowledge base answers the same question correctly, cites the exact chunk, and he repeats it through the API with a knowledge base id, model id and session id. No magic, just a well-organised index.

## Who should watch

Teams on AWS choosing between pgvector, OpenSearch and the rest, and anyone who wants to see a managed RAG pipeline end to end before deciding whether to build their own. Engineers off AWS can still take the comparison criteria (existing skills, hybrid search, latency, graph needs) to any vendor.

## Related Conf42 talks

- Akanksha Sheoran on [why data decides GenAI success](https://www.conf42.com/Large_Language_Models_LLMs_2024_Akanksha_Sheoran_growth_Innovation_data), the data-strategy view from AWS at the same event.
- Suraj Muraleedharan on [operational excellence for LLMs on Amazon Bedrock](https://www.conf42.com/Large_Language_Models_LLMs_2024_Suraj_Muraleedharan_amazon_bedrock_operational), also at Conf42 Large Language Models (LLMs) 2024.
- Zain Hasan on [advanced RAG techniques for chatbots](https://www.conf42.com/Large_Language_Models_LLMs_2024_Zain_Hasan_chatbots_retrievalaugmented_building), where hybrid search and re-ranking get their own sections.

[Watch Samuel Baruffi's talk](https://www.conf42.com/Large_Language_Models_LLMs_2024_Samuel_Baruffi_aws_empowered_rag)

[Watch the talk on YouTube](https://youtu.be/2xhalsIDYco).

## Watch the talk

[Vectoring Into The Future: AWS Empowered RAG Systems for LLMs](https://www.conf42.com/Large_Language_Models_LLMs_2024_Samuel_Baruffi_aws_empowered_rag) at Conf42 Large Language Models (LLMs) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

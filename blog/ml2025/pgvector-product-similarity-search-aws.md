# You may not need a separate vector database for product search

Conf42 Blog, 2026-11-29. https://www.conf42.com/blog/ml2025/pgvector-product-similarity-search-aws

In short: Sowjanya Pandruju of AWS at Conf42 Machine Learning 2025 on product similarity search with Bedrock embeddings and PostgreSQL pgvector on RDS or Aurora.

If your product catalogue already lives in PostgreSQL, the vectors can live there too. At Conf42 Machine Learning 2025, Sowjanya Pandruju, a cloud application architect at Amazon Web Services, builds up from generative AI basics to a product similarity search that stores embeddings next to product metadata with the pgvector extension on Amazon RDS or Aurora PostgreSQL.

The first half is a gentle primer on foundation models, vectors and embeddings; the second half compares AWS vector stores and ends with working SQL. It's an AWS talk using AWS services, and it says so up front.

## From foundation models to vectors

Pandruju starts with the vocabulary. Foundation models are pre-trained on large amounts of unstructured data and can be customised three ways: instruction-based fine-tuning on example prompts and desired outputs, domain adaptation on specialised data like medical, legal or financial text, and information retrieval that connects the model to external data so answers stay current without retraining. She notes that the retrieval route is popular precisely because most organisations can't afford to keep retraining.

Then vectors: an ordered list of numbers that turns real-world data into something a model can compare. An embedding is a vector that captures meaning, so similar items land close together, like two similar movies in a recommendation system. Her pipeline sketch: raw documents, images and audio go through Amazon Bedrock to produce embeddings, which are stored in a vector database for similarity search.

## Picking a vector store on AWS

The comparison is the most useful slide for anyone choosing. Amazon Kendra suits low-code teams who want rapid deployment: semantic search with 40-plus connectors, and it handles chunking, embeddings and algorithm choice for you. Amazon OpenSearch Service supports dense vector fields and k-nearest-neighbour search, a good fit if you already run OpenSearch, prefer NoSQL and want low latency. And Amazon RDS or Aurora PostgreSQL with pgvector suits teams that prefer SQL and want application data and AI vectors in the same database for governance and speed.

## Why Postgres

Her case for PostgreSQL is practical. pgvector adds a native vector type and similarity search. You can store structured data like product metadata alongside vectors and run hybrid queries that combine filters with similarity. Postgres is mature and trusted for critical workloads. And it can be cost-effective because you skip running a separate specialised vector database for many use cases.

pgvector supports three similarity metrics, each with its own operator: Euclidean distance for straight-line closeness, cosine similarity for direction rather than magnitude (the usual choice for text embeddings), and inner product for normalised embeddings, where a higher dot product means more similar.

## The SQL is the demo

The example is deliberately small. Create a table with a product ID and an embedding column of type vector. Insert a few rows with toy embeddings (in production these come from your model). Then select products ordered by Euclidean distance to a query vector, limited to two results. That's a nearest-neighbour search written as an ORDER BY, which is the whole pitch: if your team already knows SQL, the learning curve is short.

Her summary of the benefits: unified storage of metadata and embeddings, flexible similarity metrics, hybrid queries that mix SQL filters with semantic matching, and no extra database to operate.

## Who should watch

Developers and architects on AWS who are adding semantic or similarity search to an existing Postgres-backed product. If you already know embeddings well, skip ahead to the vector store comparison and the pgvector section.

## Related Conf42 talks

- Stephen Batifol with [Vector Databases 101](https://www.conf42.com/Machine_Learning_2024_Stephen_Batifol_vector_databases_work).
- Siddharth Pratap Singh on [vector-based semantic search for information retrieval](https://www.conf42.com/Python_2025_Siddharth_Pratap_Singh_search_vector_semantic).
- Alejandro Duarte on [RAG in production: challenges, techniques and solutions](https://www.conf42.com/Database_DevOps_2026_Alejandro_Duarte_llm_vectors_semantic).

[Watch Sowjanya Pandruju's talk](https://www.conf42.com/Machine_Learning_2025_Sowjanya_Pandruju_search_learning_advanced)

[Watch the talk on YouTube](https://youtu.be/e_TkrXLQBhc).

## Watch the talk

[Machine Learning for Advanced AI Search](https://www.conf42.com/Machine_Learning_2025_Sowjanya_Pandruju_search_learning_advanced) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

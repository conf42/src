# Milvus splits a vector database into pods so it can scale like one

Conf42 Blog, 2026-12-11. https://www.conf42.com/blog/kubenative2024/milvus-vector-database-kubernetes-scale

In short: Tim Spann (Zilliz) at Conf42 Kube Native 2024 on Milvus, the open source vector database built cloud native, from pip install to billions of vectors

A vector search library is fine until you need durability, replication, deletes and a thousand people querying at once. At Conf42 Kube Native 2024, Tim Spann, Principal Developer Advocate at Zilliz, makes the case for Milvus, the open source vector database whose architecture looks a lot like any other well-behaved Kubernetes application: stateless proxies, separate workers for querying, data and indexing, a message log in the middle and object storage underneath.

Tim works for the company behind Milvus and its managed version, Zilliz Cloud, and says so. The talk is half architecture, half live demos, with plenty of cats.

## Why not just bolt a library onto Postgres?

Tim is fair to the alternatives. Libraries such as FAISS, Annoy and HNSW are great for prototyping and, per his slides, comfortable up to around a million vectors; Milvus uses some of them under the covers. Existing databases with an approximate nearest neighbour plug-in, such as PostgreSQL, Elasticsearch or MongoDB, cover the middle ground. A purpose-built vector database earns its place when you need billion-plus scale, full CRUD, real-time search, top-k, range and hybrid search, multi-vector queries and a distributed deployment.

The motivating data is unstructured: images, video, audio, PDFs, logs. His slides cite IDC estimates that 80% of new data will be unstructured, and that 90% of unstructured data is never analysed. Embedding models turn it into vectors; the database makes those vectors durable and searchable.

## What does Milvus look like on Kubernetes?

The architecture slide will look familiar. Proxies sit behind a load balancer as the access layer. Coordinators handle the root, query, data and index work. Worker nodes for query, data and index scale out independently, so a burst of searches does not starve ingestion. Kafka or Pulsar serves as the log broker, so data is not lost and nothing waits on anything else, etcd holds metadata and coordination, and MinIO, S3 or Azure Blob stores logs, snapshots and index files. Compute and storage are decoupled, so the cluster can shrink as easily as it grows.

On scale, his slides claim 10 billion vectors of 1,536 dimensions in a single Milvus or Zilliz Cloud instance and around 100 billion vectors in one of the largest deployments. Milvus supports 15 index types, including HNSW, IVF variants with quantisation, DiskANN for datasets that should not live in RAM, and GPU indexes such as CAGRA, which came from NVIDIA.

The same code runs at every size. Start with `pip install pymilvus` and Milvus Lite in a notebook, move to Docker, then to a Kubernetes cluster with the Helm charts, or to the managed service.

"If you didn't know, it's also a bird, but we're talking about the database," Tim Spann said at Conf42 Kube Native 2024.

## The demos

Tim opens with public demos: a chatbot over open source project documentation, a reverse image search, and a multimodal search for ceiling cats where an image vector and a text vector are searched together and reranked into one result. Then he moves to his own code: a Zilliz Cloud free-tier cluster browsed with Attu, the open source GUI, showing JSON metadata filters, partition keys, tunable consistency, vector search from an uploaded image and generated query code. A Python job pulls Medium RSS feeds, embeds them with a Hugging Face Sentence Transformers model on his laptop CPU, and inserts them into Milvus; a LangChain RAG loop answers questions over the collection and posts the results to Slack.

His argument for RAG is practical: better and more relevant answers, fewer hallucinations, and with local models through Ollama, data that never leaves your hands.

## Who should watch

Platform engineers asked to run a vector database for an AI team, and developers choosing between a plug-in and a dedicated store. The architecture section is the part to study; the demos show how little code the happy path takes.

## Related Conf42 talks

- Stephen Batifol on [how vector databases work](https://www.conf42.com/Machine_Learning_2024_Stephen_Batifol_vector_databases_work) at Conf42 Machine Learning 2024.
- Zain Hasan on [vector databases](https://www.conf42.com/Machine_Learning_2023_Zain_Hasan_vector_databases) at Conf42 Machine Learning 2023.
- Alejandro Duarte on [LLMs, vectors and semantic search](https://www.conf42.com/Database_DevOps_2026_Alejandro_Duarte_llm_vectors_semantic) at Conf42 Database DevOps 2026.

[Watch Tim Spann's talk](https://www.conf42.com/Kube_Native_2024_Tim_Spann_cloud_native_open_source_vector_databases)

[Watch the talk on YouTube](https://youtu.be/X5fR2SIS8x8).

## Watch the talk

[Unleashing the Potential of Cloud Native Open Source Vector Databases](https://www.conf42.com/Kube_Native_2024_Tim_Spann_cloud_native_open_source_vector_databases) at Conf42 Kube Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

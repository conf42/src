# Vector databases, from the second-to-last layer to HNSW

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/ml2024/vector-database-indexes-explained

In short: Stephen Batifol (Zilliz) at Conf42 Machine Learning 2024 on how vector databases work, from embeddings and distance metrics to FLAT, IVF, PQ and HNSW

Plenty of teams run a vector database; far fewer can explain what an index actually does with their embeddings. At Conf42 Machine Learning 2024, Stephen Batifol, Developer Advocate at Zilliz (the maintainer of the open-source Milvus vector database), opens the box: where vectors come from, how similarity is measured, and how FLAT, IVF, quantisation and HNSW trade accuracy for speed and memory.

It's a 101 in name, but it goes deeper than most: by the end you can reason about index choice instead of copying a default.

## Can't I just use NumPy?

Technically yes, he says, at a thousand embeddings. At scale you hit the questions libraries don't answer: hybrid search and filtering, billions of vectors, multi-tenancy, whether data lives in memory, on disk or in S3, security, and updating embeddings. SQL and NoSQL databases struggle too: they're inefficient in high-dimensional spaces and lack vector indexes. His reason for a dedicated database: unstructured data is about 80% of the world's data, and vector operations are too computationally heavy for traditional database infrastructure.

## Where does a vector come from?

Run your data through a deep learning model trained on the right kind of data, then cut off the last layer, because you want what the model learned, not its prediction. "And the second to last layer contains all the semantic information without doing the prediction," Stephen Batifol said at Conf42 Machine Learning 2024.

Embedding model choice matters. He lives in Germany and works with German documents, so OpenAI's embeddings aren't always enough; he uses Jina AI and points people at the Hugging Face leaderboards. Similar things land close together in vector space, which is what makes search work. Use cases go well beyond RAG: recommendations, semantic, image, video and audio search, molecular similarity, anomaly detection for fraud, and multimodal RAG.

## Which distance metric?

Rule of thumb: match the metric used to train your embedding model. Euclidean (L2) measures straight-line distance and is sensitive to magnitude, so it suits simpler encodings like locality-sensitive hashing. Inner product captures both orientation and magnitude. Cosine measures only the angle, is the NLP default, and is just a normalised inner product, but it is a poor fit when magnitude carries meaning, such as image embeddings based on pixel intensity.

## The index zoo

"There's not one index that is absolutely the best for everything," he said. The walk-through:

- **FLAT**: exhaustive k-nearest-neighbour. Perfectly accurate, linear in the number of vectors, doesn't scale.
- **IVF-FLAT**: partition embeddings around centroids, compare the query with centroids first, then search the closest partition. Much faster; tune `nprobe` to search more partitions so you don't miss a neighbour sitting just across a boundary.
- **IVF-SQ8**: scalar quantisation maps each float dimension to integers using per-dimension min, max and a step size.
- **IVF-PQ**: product quantisation splits vectors into sub-vectors, clusters each, and stores the nearest centroid's ID, for much stronger memory compression.
- **HNSW**: a skip list crossed with a navigable small-world graph. Search enters at the sparse top layer and descends layer by layer toward the nearest neighbour.

His index-picking guide: FLAT if you need 100% recall; standard IVF for indexes between 10 MB and 2 GB; consider PQ or HNSW between 2 GB and 20 GB; composite indexes such as IVF_PQ or HNSW_SQ from 20 GB to 200 GB; and disk-based indexes beyond that. Milvus also offers GPU indexes for workloads that need high accuracy at high speed.

## How Milvus scales

He closes with the Milvus architecture: object storage (MinIO, S3, Azure Blob) at the bottom, independent query, data and index worker nodes above it, coordinators and proxies on top. Because the workers are separate, each scales up and down on its own, which is how it reaches billions of vectors.

## Who should watch

Engineers building RAG or search who picked HNSW because a tutorial did. It's a vendor talk from Zilliz, but the first two-thirds are vendor-neutral fundamentals.

## Related Conf42 talks

- Zain Hasan on [vector databases](https://www.conf42.com/Machine_Learning_2023_Zain_Hasan_vector_databases) at Conf42 Machine Learning 2023.
- Tim Spann on [cloud-native open-source vector databases](https://www.conf42.com/Kube_Native_2024_Tim_Spann_cloud_native_open_source_vector_databases) at Conf42 Kube Native 2024.
- Daniel Svonava on [vector ops for embedding-powered apps](https://www.conf42.com/Machine_Learning_2023_Daniel_Svonava_vector_ops_embeddingpowered_apps) at Conf42 Machine Learning 2023.

[Watch Stephen Batifol's talk](https://www.conf42.com/Machine_Learning_2024_Stephen_Batifol_vector_databases_work)

[Watch the talk on YouTube](https://youtu.be/x0rVU3DnZcc).

## Watch the talk

[Vector Databases 101 - How do they work?](https://www.conf42.com/Machine_Learning_2024_Stephen_Batifol_vector_databases_work) at Conf42 Machine Learning 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

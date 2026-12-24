# Real-time personalisation is a retrieve, rank and cache problem

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/python2025/real-time-personalization-retrieve-rank-cache

In short: Vedant Agarwal of Walmart Global Tech at Conf42 Python 2025 on multi-tower ranking, semantic search, vector databases and caching for fast, accurate recommendations.

A recommendation that arrives after the shopper has scrolled past is just a wasted GPU cycle. At Conf42 Python 2025, [Vedant Agarwal](https://www.conf42.com/Python_2025_Vedant_Agarwal_personalization_neural_ranking), Senior Software Engineer in machine learning at Walmart Global Tech, broke real-time personalisation into the parts that decide whether it works: a two-stage retrieve-then-rank architecture, semantic search with transformers, and the vector databases and caches that keep it fast.

It is an architecture survey with e-commerce examples rather than a code walkthrough, and it doesn't disclose Walmart-specific numbers. It is a good map of the moving parts for anyone about to build or inherit a ranking system.

## The four ways personalisation fails

Agarwal starts with the failure modes. High latency, because shoppers expect instant responses and slow recommendations break the session. Inaccurate suggestions, which erode trust. Poor relevance, which shows up directly as missed sales and fewer repeat customers. And scale, because the data grows with the business and the system has to stay quick anyway. Every later section is aimed at one of these four.

## Retrieve wide, then rank narrow

His main accuracy tool is the multi-tower architecture, which splits the work in two. Tower one does retrieval: narrow a huge catalogue to a manageable set by general relevance, his example being 100 products. Tower two ranks that set using the user's browsing history and other context. The split is what makes it scalable: the expensive model only sees a hundred candidates, not millions.

Semantic search improves the retrieval side. Embeddings and vector similarity match intent instead of keywords, so a search for affordable running shoes also finds what the catalogue calls budget-friendly or economical, and one for comfortable office chairs surfaces ergonomic and memory-foam models. Transformer models such as BERT and T5 handle the long, layered queries, like budget laptops with good battery life, because self-attention relates every part of the query to every other part and knows that affordable applies to the headphones while noise cancelling is a feature. For production he points to smaller distilled transformers plus pruning and quantisation to keep the compute bill sane.

## Speed comes from four boring tricks

The latency section is the most practical:

- **Vector databases** such as Pinecone, using approximate nearest neighbour search and indexes like HNSW (hierarchical navigable small world) so similarity search stays fast across millions of items, with ranking models refining the results.
- **Model optimisation**: quantisation, pruning and knowledge distillation, so a recommender can predict quickly even on constrained devices.
- **Caching** of embeddings, user profiles and popular query results, with smart invalidation so trending items during a flash sale stay fresh, layered from in-memory stores through message queues to distributed caches, and edge computing to serve users from nearby servers.
- **Batch inference** that groups queries for GPUs or TPUs during busy periods.

None of these is novel on its own, which is his point: personalisation at scale is mostly the discipline of applying all four together.

## From relevance to conversions

The conversion section covers behavioural embeddings built from clicks, purchases and browsing (a sports-gear browser gets gym equipment and running shoes), neural networks that enrich catalogue data with tags such as summer wear or low sodium, and hybrid retrieval that combines keyword and semantic search. He closes the loop with dynamic feature pipelines that update session and trending features on the fly, plus A/B testing and monitoring of latency and conversion to keep tuning.

## Who should watch

ML and backend engineers building search or recommendations in e-commerce, especially those moving from keyword search to embeddings. Teams already running two-tower retrieval with a vector store will recognise the blueprint and may want the Chaos Engineering version below, which leans on operations.

## Related Conf42 talks

- [Real-Time Personalization at Scale: Neural Ranking Systems and Operational Breakthroughs](https://www.conf42.com/Chaos_Engineering_2025_Vedant_Agarwal_personalization_ranking_systems) by Vedant Agarwal at Conf42 Chaos Engineering 2025, his follow-up on running these systems.
- [ML-Powered Search & Recommendation 101](https://www.conf42.com/Machine_Learning_2025_Sergey_Polyashov_recommendation_search_scalable) by Sergey Polyashov at Conf42 Machine Learning 2025, the fundamentals from first principles.
- [Vector Databases 101 - How do they work?](https://www.conf42.com/Machine_Learning_2024_Stephen_Batifol_vector_databases_work) by Stephen Batifol of Zilliz at Conf42 Machine Learning 2024, for what happens inside the index.

[Watch Vedant Agarwal's talk](https://www.conf42.com/Python_2025_Vedant_Agarwal_personalization_neural_ranking) or the [YouTube recording](https://youtu.be/ATKLVC9FncM).

## Watch the talk

[Mastering Real-Time Personalization: Innovations in Neural Ranking Architectures](https://www.conf42.com/Python_2025_Vedant_Agarwal_personalization_neural_ranking) at Conf42 Python 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

# Recommenders are a funnel: millions of items in, about 50 out

Conf42 Blog, 2026-11-30. https://www.conf42.com/blog/ml2025/recommender-funnel-candidates-to-top-fifty

In short: Microsoft's Sergey Polyashov explains at Conf42 Machine Learning 2025 how search and recommendation systems retrieve, rank and scale, and why they scale unlike LLMs.

A recommender system is a funnel that starts with millions or billions of items and ends with roughly 50 on your screen. At Conf42 Machine Learning 2025, Sergey Polyashov, Principal Software Engineering Manager at Microsoft, who has led video search, personalised video recommendations and product search at Yandex and Microsoft, walked through each stage of that funnel and explained why the tricks that scale LLMs do not simply carry over to recommendations.

It is billed as a 101, and it is one: compact, well organised, and dense enough that experienced engineers will still pick up a few names to look up.

## Short-term clicks are easy to measure and easy to overfit

Polyashov starts with why the systems matter (he cites recommendations driving about 30% of YouTube views, 35% of Amazon purchases and 80% of what people watch on Netflix) and then with what to optimise. Short-term targets such as clicks, watch time and purchases give fast feedback but tempt you into chasing immediate interest. Long-term targets such as retention, subscription renewal and content diversity are harder to measure and closer to real user value. A system that only optimises clicks eventually learns to serve the same five things forever.

He also makes a point many intro talks skip: logging is part of the model. Every click, scroll and dwell feeds offline training and evaluation, and if you log incorrectly you train on biased, broken labels.

## The funnel, stage by stage

The multi-stage pipeline he describes:

1. **Query and user understanding**: what this user has done, and what they want right now.
2. **Candidate generation**: high recall, around 10,000 items, with diversity, freshness and popularity in the mix.
3. **Pre-ranking**: lightweight models, often gradient boosted trees or small neural networks, cut that to about 1,000.
4. **Heavy ranking (L2/L3)**: deep networks or transformers score each remaining candidate to pick the top 50 or so, judged by NDCG.
5. **Final re-ranking**: business rules for category diversity, boosting new items, sponsored content and policy compliance.

Cheap models early for speed, expensive models late for accuracy. That ordering is the whole performance budget.

## Candidate generation is a mix, not a choice

For retrieval, Polyashov lists approximate nearest neighbour search with libraries such as FAISS from Meta and ScaNN from Google and algorithms like HNSW, fed by embeddings from collaborative filtering (ALS is fast but weak on cold start) or content-based two-tower models. Random walks over item graphs help diversity and cold start. Search systems lean on inverted indexes with BM25, which scale to trillions of documents through sharding. And simple heuristics like popularity, recency and subscriptions still earn their place when latency matters. Production systems combine several.

## Gradient boosting still owns the last mile

On ranking, his summary is pragmatic. Gradient boosted trees such as XGBoost and LightGBM remain the common final ranker: fast, debuggable, good on structured features. Deep networks capture richer interactions, handle sequences and high-cardinality features, and scale better with data, but cost more and are harder to explain. A typical hybrid uses neural networks upstream for embeddings and features, then separate boosted models predicting relevance, click probability and conversion, combined by business goal.

For scaling neural recommenders he covers two-tower late fusion (item embeddings computed offline), contrastive learning with hard negative mining, embedding compression through hashing, quantisation and distillation, bias correction with a context-aware tower used in training and dropped at inference, and transformer encoders for user behaviour sequences.

## Why recommenders do not scale like LLMs

The most thought-provoking slide contrasts the two worlds. LLMs and vision models get long dense inputs, strong supervision, a universal pretraining task and tolerance for seconds of latency. Recommenders deal with huge embedding tables, millisecond budgets, short sparse behaviour sequences and implicit feedback, with no clean scaling law. Making the model bigger runs into bias, noise and diminishing returns. He closes with the trends pushing on that limit: Meta's 2024 research on trillion-parameter sequential transducers, graph neural networks for the long tail, and reinforcement learning for long-term goals and exploration.

## Who should watch

Engineers joining a search or recommendations team, or backend developers who want the vocabulary before their first design review with one. Specialists will know the material but may enjoy the scaling comparison.

## Related Conf42 talks

- Vedant Agarwal on [real-time personalisation with neural ranking systems](https://www.conf42.com/Chaos_Engineering_2025_Vedant_Agarwal_personalization_ranking_systems).
- Laura Ham on [building a search application with the Weaviate vector search engine](https://www.conf42.com/Machine_Learning_2022_Laura_Ham_build_search_application_vector_search_engine_weaviate).
- Siddharth Pratap Singh on [vector-based semantic search](https://www.conf42.com/Python_2025_Siddharth_Pratap_Singh_search_vector_semantic).

[Watch Sergey Polyashov's talk](https://www.conf42.com/Machine_Learning_2025_Sergey_Polyashov_recommendation_search_scalable)

[Watch the talk on YouTube](https://youtu.be/SC87DOtXpqY).

## Watch the talk

[ML-Powered Search & Recommendation 101: From Core Concepts to Scalable Systems](https://www.conf42.com/Machine_Learning_2025_Sergey_Polyashov_recommendation_search_scalable) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

# Vector search finds the products your keywords never mention

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/python2025/vector-search-finds-what-keywords-miss

In short: Siddharth Pratap Singh of Walmart Labs at Conf42 Python 2025 on how embedding-based search works, from document pipelines to nearest-neighbour indexes.

Type "birthday gift for a 10 year old who likes science" into a keyword search engine and it goes looking for products whose listings contain those words. Almost none do. At Conf42 Python 2025, [Siddharth Pratap Singh](https://www.conf42.com/Python_2025_Siddharth_Pratap_Singh_search_vector_semantic), Staff Data Scientist at Walmart Labs, used that query to explain why vector search beats token matching: sellers list astronomy kits and science kits, not gift ideas for curious ten-year-olds, and only a system that matches meaning connects the two.

It is a conceptual tour rather than a code walkthrough, aimed at people who have heard "embeddings" in every meeting and want the architecture laid out end to end.

## Three generations of search

Singh starts with a short history. Token-based search did plain word matching, fine until human language got ambiguous, which it does constantly. Early semantic search tried to understand intent and context, but the models of the time were not good enough. Vector search is what you get when modern machine learning and NLP finally make that idea work: text becomes high-dimensional vectors, and similar meanings land near each other in that space.

He touches on the network families that produce those representations (RNNs for sequences, CNNs for local patterns, transformers for long-range dependencies) and on the index structures that make lookups fast, naming KD-trees and locality-sensitive hashing. The trade-off he keeps returning to is the one every search engineer lives with: speed, memory and accuracy, pick a balance.

## The pipeline has three moving parts

The implementation section is the most useful for builders. First, a document pipeline cleans raw text, splits it into chunks such as sentences or paragraphs, and runs it through an embedding model; stemming, lemmatisation and stop-word removal can help. Second, the query goes through the same model so query and documents share one vector space with the same dimensionality. Third, the index runs nearest-neighbour search to find the closest documents.

Then comes the part demos usually skip: ranking. Singh points out that semantic closeness is only one signal. Production systems also weigh document quality, historical popularity with users on the platform and user preferences. In other words, the vector index gets you candidates, and the ranking layer still has to earn its keep.

## Same idea, many domains

The applications section ranges widely. In e-commerce, vague queries finally return relevant products. In healthcare, records and papers that use different terminology for the same thing become findable, under the privacy rules that field demands. Academic search can link papers that are semantically close even without shared citations. Media recommendation and legal precedent search get the same treatment. The common thread is that the user does not have to guess the exact words the author used.

## The hard parts are still being worked on

Singh is candid that scale is the open problem: ever-growing data, distributed environments where things still have to be fetched fast, and embedding models that keep improving and need re-evaluating. He also points at privacy-preserving search across decentralised databases as a direction, a theme he picked up again in a later Conf42 talk.

## Who should watch

Backend and data engineers about to add semantic search to a product, and product people who need the vocabulary to talk to them. If you already run a vector database in production, the talk will mostly confirm what you know; the ranking-signals point is still worth a slide in your next design review.

## Related Conf42 talks

- [Privacy-Preserving Search: Innovations, Applications, and Performance Benchmarks](https://www.conf42.com/Golang_2025_Siddharth_Pratap_Singh_search_privacy_performance), Singh's follow-up at Conf42 Golang 2025.
- [Build your own search application with vector search engine Weaviate](https://www.conf42.com/Machine_Learning_2022_Laura_Ham_build_search_application_vector_search_engine_weaviate) by Laura Ham at Conf42 Machine Learning 2022.
- [Vector Ops: How to run vector embedding-powered apps in production](https://www.conf42.com/Machine_Learning_2023_Daniel_Svonava_vector_ops_embeddingpowered_apps) by Daniel Svonava at Conf42 Machine Learning 2023.

[Watch Siddharth Pratap Singh's talk](https://www.conf42.com/Python_2025_Siddharth_Pratap_Singh_search_vector_semantic) or the [YouTube recording](https://youtu.be/oTgAW-88VB0).

## Watch the talk

[Transforming Search: Vector-Based Semantic Search for Enhanced Information Retrieval](https://www.conf42.com/Python_2025_Siddharth_Pratap_Singh_search_vector_semantic) at Conf42 Python 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

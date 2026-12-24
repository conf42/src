# Semantic search is easy until you have 1.5 million records

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/llms2024/semantic-search-pitfalls-bmw-catalog

In short: Ben Fistein (Semantee.ai) at Conf42 LLMs 2024 on the pitfalls of semantic search in production, from embedding cost to keyword fallback and SQL

Type *cheap car suitable for my dog* into a catalogue of about 100 BMWs and you get three Active Tourers with roomy boots. At Conf42 LLMs 2024, Ben Fistein, co-founder of Semantee.ai, showed that demo at the end of a short talk on semantic search, and spent most of it on the part vector database marketing skips: everything between we have vectors and users get good results.

It is a founder's talk about his own product, and it is brief. The useful bit is a list of production problems his team hit, which applies whatever stack you pick.

## What is a vector database, in two dimensions?

Fistein's primer uses the old king, queen, man, woman example with toy coordinates: king at (1, 1), man at (1, 1.5), queen at (2, 2), woman at (2, 2.5). Man sits closer to king than to queen because the words are semantically linked. Real systems store text, images or audio as vectors, compare them with cosine, Euclidean or Jaccard distance, and use an approximate nearest neighbour index (HNSW in Semantee's case) to find the closest matches.

The technology is not new. He dates it back to around 2005, with MonetDB, but LLMs made it practical, and he quotes Gartner's prediction that about 30% of enterprises will have adopted vector databases by 2026.

## Where does it break in production?

Most vendors give you one piece, either the vector model or the LLM, and leave the plumbing to you. His list of questions you will have to answer:

- **Which LLM?** GPT-4 is neither the cheapest nor always the best. He notes it effectively works through English, so results can differ by query language; for truly multilingual search you want a language-agnostic embedding model.
- **Which similarity algorithm?** Each has trade-offs; pick for the use case.
- **What about large datasets?** This is the big one. Their first customer had 1.5 million records, and Fistein said at Conf42 LLMs 2024 that "1.5 million records using GPT four would have taken several years just to get vectors from", at a cost of hundreds of thousands of dollars. Optimising embedding generation was where the work went.
- **How to curb cost?** Use a big model for generation and a much smaller one for search.
- **Re-indexing.** Catalogues change daily, and every change means re-embedding.
- **Integration.** It has to plug into the customer's existing systems, which for them meant exposing everything as REST endpoints.

## When should you not use semantic search at all?

The hybrid section is the most practical part. A query for a red house between 200 and 400 square metres with a garage is mostly structured filters, and Fistein reckons almost no model besides GPT-4 parses it correctly anyway. Hand the parameters to keyword or SQL search and use semantics for the fuzzy bits. As for someone typing red car: "Probably overkill to use semantic search for that."

Since nearly every e-shop has a SQL database underneath, you also need a way to translate a semantic query into SQL. He doesn't say how they did it, only that it took a lot of tuning.

## What else is it good for?

Beyond search: routing support tickets or incidents by category, similar-image search, retrieval for chatbots, recommendations by meaning (nose drops suggest tissues and allergy relief), anomaly detection for banks hunting out-of-pattern behaviour, and matching long documents to similar ones. Semantee also renders results on an interactive 3D map of semantic proximity, which is optional but fun.

The demo closes it out. A query for extravagant cars for successful managers returns the XM, BMW's most expensive SUV, plus two fully specced models in loud colours. The model got extravagant right.

## Who should watch

Product engineers about to add semantic search to a catalogue or knowledge base, who want the list of traps before they start. If you need implementation detail on how Semantee solved them, the talk names the problems more than the solutions.

## Related Conf42 talks

- Laura Ham on [building a search application with the Weaviate vector search engine](https://www.conf42.com/Machine_Learning_2022_Laura_Ham_build_search_application_vector_search_engine_weaviate) at Conf42 Machine Learning 2022.
- Zain Hasan on [building chatbots with retrieval augmented generation](https://www.conf42.com/Large_Language_Models_LLMs_2024_Zain_Hasan_chatbots_retrievalaugmented_building) at Conf42 LLMs 2024.
- Ofer Mendelevitch on [measuring hallucinations in RAG](https://www.conf42.com/Large_Language_Models_LLMs_2024_Ofer_Mendelevitch_rag_measuring_hallucinations) at the same event.

[Watch Ben Fistein's talk](https://www.conf42.com/Large_Language_Models_LLMs_2024_Ben_Fistein_future_search)

[Watch the talk on YouTube](https://youtu.be/lDUMDr4gL_U).

## Watch the talk

[The future of search](https://www.conf42.com/Large_Language_Models_LLMs_2024_Ben_Fistein_future_search) at Conf42 Large Language Models (LLMs) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

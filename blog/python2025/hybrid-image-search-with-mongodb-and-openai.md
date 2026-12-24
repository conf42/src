# Hybrid image search in MongoDB: when keywords miss the Porsche

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/python2025/hybrid-image-search-with-mongodb-and-openai

In short: Shannon Lal of Designstripe at Conf42 Python 2025 combines MongoDB text search, OpenAI embeddings and reciprocal rank fusion for image search.

Search a library of image descriptions for *automobile* and keyword search returns nothing, even though there is a red Ferrari and a black Porsche in there. At Conf42 Python 2025, Shannon Lal, VP Technology and Engineering at Designstripe, shows how his team combined MongoDB text search with OpenAI vector embeddings into one hybrid query, and what they still haven't solved.

Designstripe generates ready-to-publish social media posts from a scraped *brand DNA* (industry, tone, fonts, colours, logos). Each post needs an image, and the goal is to pull in the user's own uploaded or generated images when they fit the topic. That means matching a post about SVG illustrations to a picture whose description says *a woman with a dog working at her desk*.

## Text search finds words, vector search finds meaning

The demo makes the gap obvious. Plain text search for *car* returns the Ferrari, whose description contains the word, but not the Porsche, whose description doesn't. *Automobile* returns nothing at all. Keyword search is doing its job; the job is the wrong one.

The fix starts at upload time. When an image is stored in Google Cloud Storage, its description goes to the OpenAI embeddings API, and the resulting vector is saved in the same MongoDB document as the text, user ID and metadata. A vector search index on that field (Lal shows 512 dimensions, cosine similarity, and a filter path on user ID because images are per user) then lets *automobile* find both sports cars. Bigger dimensions tend to give better results and cost more storage, a trade he returns to later.

## One aggregation, two searches

Vector search has its own blind spot: ask for *black automobile* and you want the keyword *black* to count. Hybrid search runs both. In MongoDB that is one aggregation pipeline: a `$vectorSearch` stage, then a `$unionWith` on the same collection whose sub-pipeline runs a text search with a compound query and the same user filter. One round trip, two result sets.

Merging them is the interesting part. Lal follows MongoDB's reciprocal rank fusion recipe: each result gets a score based on its position in its own list rather than its raw search score (the constant in his example is 60), the vector and text ranks are combined per document, and the merged list is sorted. Weights let you favour text or vector results.

## Thresholds keep the hockey scene out

Rank fusion alone still surfaced a picture of kids playing hockey on a pond for *black automobile*, because similarity search always returns its nearest neighbours, relevant or not. The team added a match stage before the rank calculation that drops anything under a minimum vector score and a minimum text score. He suggests starting around 0.6 to 0.7 and tuning.

## The hard part is relevance, not setup

The candid ending is the best section. Setup is relatively easy; most of the time goes into making results good. User libraries are small, and MongoDB told the team its vector search is optimised for larger data sets, so four or five candidates don't always rank well. They are experimenting with giving vectors more weight for longer queries, with text boosting, and with larger embedding models (they moved from Ada to the newer text-embedding-3 models and saw better results with bigger vectors). The next idea is a final LLM pass that reorders the top 20 results and discards irrelevant ones, accepting extra cost and latency.

## Who should watch

Python developers already on MongoDB who want semantic search without adding a separate vector database, and anyone about to discover that *just add embeddings* is step one of ten. It is a walkthrough of the aggregation stages, not a FastAPI or ORM tutorial; Lal deliberately cut that.

## Related Conf42 talks

- [Laura Ham on building a search application with the Weaviate vector search engine](https://www.conf42.com/Machine_Learning_2022_Laura_Ham_build_search_application_vector_search_engine_weaviate) (Conf42 Machine Learning 2022)
- [Maximilian Schattauer on using LLMs for question-based document ranking](https://www.conf42.com/Prompt_Engineering_2025_Maximilian_Schattauer_retrievers_documents_ranking) (Conf42 Prompt Engineering 2025), close to the LLM re-ranking step Lal plans next
- [Joe Karlsson on MongoDB schema design best practices](https://www.conf42.com/JavaScript_2020_Joe_Karlsson_mongodb_schema_design) (Conf42 JavaScript 2020)

[Watch Shannon Lal's talk](https://www.conf42.com/Python_2025_Shannon_Lal_image_search_python)

[Watch the talk on YouTube](https://youtu.be/_wq6BP9Es10).

## Watch the talk

[Hybrid Image Search in Python with Motor, MongoDB, and OpenAI](https://www.conf42.com/Python_2025_Shannon_Lal_image_search_python) at Conf42 Python 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

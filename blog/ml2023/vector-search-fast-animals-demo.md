# Keyword search finds nothing for fast animals, and a vector database finds a cheetah

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/ml2023/vector-search-fast-animals-demo

In short: Zain Hasan (Weaviate) at Conf42 Machine Learning 2023 on how vector databases embed, index and search unstructured data, then feed LLMs context

Search 100,000 Wikipedia paragraphs for the exact string "fast animal" and you get an empty list. Ask a vector database for the concept and you get a gazelle, a cheetah and a bobcat. Zain Hasan, Senior Developer Advocate at Weaviate, used that contrast at Conf42 Machine Learning 2023 to explain what vector databases are, how they scale to billions of objects, and why they became the memory layer for large language models.

It is a genuine intro, as the title promises, with a live demo that goes further than most.

## What is wrong with keyword search?

Keyword search is string matching. Search a set of articles for Python and it will not find one titled programming languages for data scientists, and it cannot tell the snake from the language anyway. Semantic search understands both the query and the documents and matches on meaning. Hasan remembers his first encounter with the idea as a light bulb moment: "why doesn't everybody just use vector databases?"

## How does a vector database understand data?

Two hurdles stand in the way. First, making sense of unstructured data: text, images, audio, video. A machine learning model turns each object into a vector, and in the resulting vector space similar things land close together (the word cat near a photo of a cat, far from banana). Real spaces run to 300, 600 or 2,000 dimensions; more dimensions preserve more of the original, like summarising a book in a chapter instead of a page.

Second, doing it at scale. A vector database stores both the objects and their vectors, supports full CRUD as data changes, combines similarity search with structured filtering (only animals, then the ones you can cook), and answers many queries per second. Brute-force comparison against every vector would take hours, so it uses approximate nearest neighbour search, HNSW in Weaviate's case: a layered graph where you enter at a sparse top layer and descend, doing far fewer distance computations. The price is in the name: approximate, not guaranteed exact.

## What does Weaviate add?

Weaviate is open source and modular: plug in an open model such as ResNet-50, one from Hugging Face, or a hosted one from OpenAI, Cohere or Google's PaLM (integrated, he notes, the week before), or bring your own vectors. Supported modalities are whatever your model understands. Results can be piped onward, to re-ranking, question answering or an LLM.

## The demo

On Weaviate Cloud Services, Hasan loads 100,000 Wikipedia paragraphs with a schema that sets a multilingual text vectorizer and dot-product distance, batching 100 objects at a time. A query for a programming language used for machine learning returns Python, then C++, then central processing unit. Because the model is multilingual, he queries for great movies in Chinese and Hindi and vacation spots in Farsi and still gets relevant English articles back.

Then generative search, or retrieval augmented generation: find famous basketball players, then have OpenAI's model write interview questions for each one from the retrieved paragraph. A grouped task sends 15 retrieved documents at once to ask which player was most accomplished. The retrieval is not flawless (basketball's inventor James Naismith shows up among the players), which is a fair reminder that the LLM's answer is only as good as the context.

As Zain Hasan said at Conf42 Machine Learning 2023, "vector databases essentially act like long term memory for these large language models." Instead of copying relevant documents into a chat window by hand, the database does the filtering over millions of documents.

## Who should watch

Engineers who keep hearing about RAG and want the fundamentals in one sitting, and anyone choosing between keyword and semantic search. It is a vendor talk that shows Weaviate, but the concepts carry over to any vector database.

## Related Conf42 talks

- Laura Ham on [building a search application with Weaviate](https://www.conf42.com/Machine_Learning_2022_Laura_Ham_build_search_application_vector_search_engine_weaviate).
- Stephen Batifol on [how vector databases work](https://www.conf42.com/Machine_Learning_2024_Stephen_Batifol_vector_databases_work).
- Zain Hasan's follow-up on [building retrieval-augmented chatbots](https://www.conf42.com/Large_Language_Models_LLMs_2024_Zain_Hasan_chatbots_retrievalaugmented_building).

[Watch Zain Hasan's talk](https://www.conf42.com/Machine_Learning_2023_Zain_Hasan_vector_databases)

[Watch the talk on YouTube](https://youtu.be/h4yC0MGWrHQ).

## Watch the talk

[A gentle introduction to Vector Databases](https://www.conf42.com/Machine_Learning_2023_Zain_Hasan_vector_databases) at Conf42 Machine Learning 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

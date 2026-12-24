# Search for animals, find the article about dogs

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/ml2022/search-for-animals-find-dogs-weaviate

In short: Laura Ham (SeMI Technologies) at Conf42 Machine Learning 2022 on how vector search engine Weaviate finds meaning in unstructured data

Search a keyword index for animals and an article about how dogs were domesticated never shows up, because it never uses the word. Laura Ham, ML Product Researcher at SeMI Technologies (the company behind Weaviate), uses that one example at Conf42 Machine Learning 2022 to explain vector databases from first principles, then queries a live Weaviate instance to prove the point.

It is an introduction with live demos, and in hindsight a well-timed one: this is 2022, a few months before vector databases became the default answer to every retrieval question. If you want the mental model in 30 minutes, it holds up.

## Why does unstructured data break normal search?

Laura splits data into two camps. Structured data is the rows-and-columns table with an ID, a name and a city: quantitative, easy to store and query. Unstructured data is what she calls data found in the wild: long text documents, raw sensor data, images, video, audio, social media. The information is in there, but a relational schema has nowhere to put it.

Her dog article is the whole argument in one search box:

"As humans, we know that animals are related to dogs, that dogs are a type of animal, so that maybe we want to see this article as a result," Laura Ham said at Conf42 Machine Learning 2022.

She points out that you already use a vector search engine every day: Google, which answers an abstract question with a concrete sentence pulled from a web page. The catch, per her slides, is that Google only indexes an estimated 0.004% of unstructured data, because the rest sits inside companies that would rather Google did not read it. Hence open source vector search you can run on your own data.

## How a vector database stores meaning

Weaviate runs data through a machine learning model as it is stored and places every object in a high-dimensional space, around 300 dimensions in her example, where position encodes meaning. The word chicken sits next to a photo of a chicken and near wolf, dog and cat, and far away from apple and banana. A query goes through the same model, lands somewhere in that space, and the engine returns its neighbours: search for kitten, get cat.

She contrasts this with a graph database. Weaviate keeps graph-style classes and relations (an article has an author and a category), but each object also gets a vector, so the category Nature lands near environment and animals and far from laptop and technology.

The pipeline she lays out has four steps:

1. **Pick an encoder (retriever) model.** Dense retrievers such as BERT, Sentence Transformers or ResNet-50 for images; or sparse retrievers like TF-IDF and BM25 that use word frequencies and skip the neural network.
2. **Import and vectorise** your data automatically.
3. **Vectorise the query** with the same model.
4. **Retrieve** with approximate nearest neighbour search, using cosine distance and an HNSW index, which keeps it fast even at millions or billions of objects.

On top of retrieval you can add reader models (question answering, named entity recognition) that extract answers from the retrieved objects, or generator models that write new text such as summaries.

## What the demo shows

Weaviate exposes RESTful endpoints for CRUD and a GraphQL API for queries. Laura's demo dataset is about 3,500 news articles. A plain Get query lists titles with no machine learning involved. Add a nearText filter for animals and the dogs article comes back first, followed by a piece about cattle, ranked by distance in vector space. Ask for certainty, a score from zero to one, and the top hit comes back at 79%.

Then she switches to question answering: who is the king of the Netherlands? Weaviate retrieves an article about the Dutch royals and a question answering model extracts King Willem-Alexander from its first sentence. A second public demo indexes all of English Wikipedia.

## What else Weaviate does

The end of the talk covers multimodal search (index images and text together, search one with the other), out-of-the-box vectorisers including Hugging Face models, OpenAI models and SeMI's own Contextionary, bring-your-own custom models, or no model at all if you supply vectors yourself. Weaviate can also classify data automatically, with kNN classification when you have labelled examples or zero-shot classification when you do not.

## Who should watch

Engineers who keep hearing about vector databases and want the plain explanation of embeddings, ANN and HNSW, plus a quick look at a real query API. If you already run a RAG stack in production, this is the prequel.

## Related Conf42 talks

- Laura Ham on [Weaviate with out-of-the-box ML models](https://www.conf42.com/Machine_Learning_2021_Laura_Ham_Weaviate_outofthebox_machine_learning_models) at Conf42 Machine Learning 2021.
- Zain Hasan on [vector databases](https://www.conf42.com/Machine_Learning_2023_Zain_Hasan_vector_databases) at Conf42 Machine Learning 2023.
- Daniel Svonava on [VectorOps and embedding-powered apps](https://www.conf42.com/Machine_Learning_2023_Daniel_Svonava_vector_ops_embeddingpowered_apps) at Conf42 Machine Learning 2023.

[Watch Laura Ham's talk](https://www.conf42.com/Machine_Learning_2022_Laura_Ham_build_search_application_vector_search_engine_weaviate)

[Watch the talk on YouTube](https://youtu.be/_V_Nd85Ihsg).

## Watch the talk

[Build your own search application with vector search engine Weaviate](https://www.conf42.com/Machine_Learning_2022_Laura_Ham_build_search_application_vector_search_engine_weaviate) at Conf42 Machine Learning 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

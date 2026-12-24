# A Slack bot that asks five LLMs at once, built on a NiFi stream

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/ml2024/nifi-milvus-slack-bot-many-models

In short: Tim Spann (Cloudera) at Conf42 Machine Learning 2024 on turning streaming events into prompts with Apache NiFi 2.0, Kafka and the Milvus vector database

Batch-load your documents into a vector store once; everything after that should arrive as a stream. At Conf42 Machine Learning 2024, Tim Spann, Principal Developer Advocate at Cloudera, built that idea live: Apache NiFi 2.0 reads his Medium RSS feed, chunks new articles into the Milvus vector database and announces them on Kafka and Slack, while a second flow listens to an open Slack channel, cleans up incoming questions and fans each one out to several open models at once.

Expect a demo-heavy talk in Spann's usual style, light on slides and generous with cat photos. The abstract's promise, streaming events converted into prompts and LLM results processed downstream, is exactly what he shows.

## Why stream into a vector store at all?

The slides quote IDC's estimate of 175 zettabytes of data globally by 2025, 80% of it unstructured: text, images, video, logs, emails, 3D models, chemical structures. Spann's split is pragmatic. The first load of existing documents and websites is a batch job and should be done carefully, double-checked. After that, a new article on Medium or a new message in Slack needs to be indexed or answered right away, so a prompt built a minute later already has the context.

He also argues for not calling the model at all when you can avoid it: put a semantic cache like GPTCache in front, because the question may have been answered already. "Let's save energy, let's save money, time, network bandwidth, don't call out if you don't need to," Tim Spann said at Conf42 Machine Learning 2024. Sometimes the vector search result is the final answer.

## What does Milvus bring?

A quick tour of the open-source vector database he uses throughout: pip-install it in a notebook, integrate with OpenAI, LangChain and LlamaIndex, dense and sparse embeddings, filtering and many index types, because one index stops being enough once data types and search patterns multiply. Multi-tenancy through collections and partitions matters in production when, for performance or legal reasons, some data shouldn't sit with other data. The architecture will look familiar to anyone who saw his Apache Pulsar talks: compute scaled separately from storage, query and index workers, an object store (MinIO for small setups), etcd for metadata and Kafka or Pulsar between components. The slides put the project at 27K+ GitHub stars and 25M+ downloads. Molecular similarity search gets a mention as a use case people don't expect.

## What changed in NiFi 2.0?

Python is now a first-class citizen: you can write full processors in Python (3.10 or newer, which he says you should be on anyway for security) and make them available to the whole NiFi cluster. His example is a geocoding processor that turns an address into latitude and longitude using an OpenStreetMap-based library, so the pipeline can tell whether a question is about a place before it goes to a model.

## How do the two demo flows work?

**Medium to Milvus**: NiFi pulls the Atom feed (ten latest articles per fetch, with older ones bulk-loaded separately), converts it to JSON, splits the items, parses the HTML into small chunks ("optimizing those chunks is always a fun exercise") and writes them to Milvus, inspected with the Attu GUI. The text also goes to Kafka, where any consumer can post to Slack, Discord, email or, in his words, a fax.

**Slack to many models**: a universal Slack listener on his open Slack group filters messages (only one channel, skip his own bots), runs prompts through a Hugging Face model to catch unsafe text (it flags a lot of safe text too, he admits) and sends each cleaned question to several models at once: Mixtral, TinyLlama, Mistral 7B, Phi-3 and Llama 3, plus a model that translates into Spanish. Answers that aren't junk get posted back. Some questions skip the LLMs: a stock price comes from a stock API, and a weather question about Wildwood, a New Jersey beach town, gets geocoded and answered by a weather service, the most useful reply in the bunch. Images posted to Slack go through the Towhee library; his cat on a purple bean bag chair is described accurately.

## Who should watch

Data engineers who already run NiFi or Kafka and want to plug LLMs into existing flows, and anyone building RAG who has only ever thought about the initial load. If you want a polished architecture review, this isn't it; if you want to see the moving parts actually move, it is.

## Related Conf42 talks

- Tim Spann on [open-source vector databases, cloud native](https://www.conf42.com/Kube_Native_2024_Tim_Spann_cloud_native_open_source_vector_databases) at Conf42 Kube Native 2024.
- Tim Spann on [Apache NiFi 2.0 Python processors](https://www.conf42.com/Python_2024_Tim_Spann_apache_nifi_2_processors) at Conf42 Python 2024.
- Stephen Batifol on [how vector databases work](https://www.conf42.com/Machine_Learning_2024_Stephen_Batifol_vector_databases_work) at Conf42 Machine Learning 2024.

[Watch Tim Spann's talk](https://www.conf42.com/Machine_Learning_2024_Tim_Spann_enriching_generative_events)

[Watch the talk on YouTube](https://youtu.be/ktVVdJB306U).

## Watch the talk

[Enriching Generative AI as Events in Real-Time Streaming Pipelines](https://www.conf42.com/Machine_Learning_2024_Tim_Spann_enriching_generative_events) at Conf42 Machine Learning 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

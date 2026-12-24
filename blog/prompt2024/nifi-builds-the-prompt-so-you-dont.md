# Let Apache NiFi build the prompt, and let Milvus skip the LLM call

Conf42 Blog, 2026-12-09. https://www.conf42.com/blog/prompt2024/nifi-builds-the-prompt-so-you-dont

In short: Tim Spann (Zilliz) at Conf42 Prompt Engineering 2024 on automating prompt building with Apache NiFi 2.0 pipelines and Milvus vector search

Most prompts arrive half-built: a user types the laziest possible question and expects the system to fill in the rest. Tim Spann, Principal Developer Advocate at Zilliz, used his Conf42 Prompt Engineering 2024 talk to argue that the filling-in is a data engineering job, and that a streaming tool such as Apache NiFi can do it without anyone hand-writing glue code. Add a vector database such as Milvus with cached answers, and some prompts never need to reach the LLM at all.

It is a short, brisk talk, and Spann says up front that he had been in hospital that week. The source code and slides are linked from the talk.

## What does prompt automation actually mean?

Tim Spann said at Conf42 Prompt Engineering 2024 that "prompt automation is really about making prompts as powerful and as easy as possible", which in practice means removing the drudgery between the question and the model. His pipeline starts with unstructured data (documents, images, logs, email, social posts, PDFs) turned into embeddings and stored in a vector database. When a query comes in, an approximate nearest neighbour search pulls back the closest matches, and those results become the context the LLM sees.

The automation happens around that query. The pipeline can pre-parse the user's input, pick or fill a prompt template, apply whatever decision logic you've set, and augment it with retrieved context before anything is sent to a model.

## Why cache prompts in the vector database?

This is the idea worth stealing. Spann suggests keeping the most popular questions in their own Milvus collection and matching new queries against them, using scalar filtering alongside vector search to catch ones that are the same or nearly the same. A hit means you already have the answer. As he puts it: "often you may not even need to call the LLM if we've got things cached."

He pairs that with the usual RAG benefits: better accuracy, fewer hallucinations, answers grounded in your own domain data, and no lock-in to one model or platform, since whatever sits in the vector database works with any model. You also keep ownership of the data. Libraries such as LangChain and LlamaIndex can build some of these prompts for you, and prompt templates cover the rest.

Milvus itself gets a quick pitch: open source, over 30,000 GitHub stars at the time, pip-installable in a notebook, and the same code runs in Docker, a big cluster or Zilliz Cloud. It supports dense and sparse embeddings, filtering and re-ranking.

## Where does NiFi fit?

A Python app is fine for many cases. For real-time workloads, Spann reaches for dataflow pipelines, with Apache NiFi as his main example (Apache Flink and other streaming tools get a mention). The pipeline does the unglamorous parts: ingest, route, clean, enrich, transform, parse, chunk and vectorise, then craft the prompt from templates or logic, call out for context, and round-trip the result to Discord, Slack, a REST interface, Kafka or SQL.

NiFi 2.0 is the version to use, he says, because it runs on recent Java and can run Python. That means the Python libraries you'd already written become pipeline steps: one of his extracts company names from a prompt before anything else happens, others caption images, filter out problematic images with a classification model, or detect facial emotions. Apache Kafka sits in the middle as the hub that distributes work to Flink, Ray, Spark or straight into Milvus. (He also notes that Prague has a good Kafka museum, the other kind.)

## What does the demo show?

Two things. A Milvus collection of live aircraft data he captures in flight, with images, latitude and metadata next to the vectors, ready for conversational queries over it. Then a small RAG example where LangChain builds the prompt from a query like "what's in this image" and returns the answer. His GitHub examples also include street-camera streaming you can chat with from Slack, and an edge use case on a Raspberry Pi.

## Who should watch

Data engineers who already run NiFi or Kafka and are being asked to make an LLM feature work, and anyone building RAG who hasn't yet thought about caching popular questions. It's an overview with a quick demo, not a long build-along, so pair it with the longer talks below.

## Related Conf42 talks

- Tim Spann on [enriching generative AI with streaming events](https://www.conf42.com/Machine_Learning_2024_Tim_Spann_enriching_generative_events) at Conf42 Machine Learning 2024.
- Tim Spann on [generative AI and streaming](https://www.conf42.com/Large_Language_Models_LLMs_2024_Tim_Spann_generative_ai_streaming) at Conf42 Large Language Models 2024.
- Stephen Batifol on [how vector databases work](https://www.conf42.com/Machine_Learning_2024_Stephen_Batifol_vector_databases_work) at Conf42 Machine Learning 2024.

[Watch Tim Spann's talk](https://www.conf42.com/Prompt_Engineering_2024_Tim_Spann_codeless_ai_automation)

[Watch the talk on YouTube](https://youtu.be/n3YWbT_oVVc).

## Watch the talk

[Codeless Generative AI Pipelines: Prompt Automation](https://www.conf42.com/Prompt_Engineering_2024_Tim_Spann_codeless_ai_automation) at Conf42 Prompt Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

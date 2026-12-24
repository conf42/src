# NiFi 2.0 finally lets Python into the flow, properly

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/python2024/nifi-2-python-processors-in-practice

In short: Tim Spann (Cloudera) at Conf42 Python 2024 on writing Apache NiFi 2.0 Python processors that feed LLMs, vector stores and transit feeds

Apache NiFi has always been a Java tool, and calling Python from it used to mean shelling out and hoping. At Conf42 Python 2024, Tim Spann, Principal Developer Advocate at Cloudera, shows what changed in NiFi 2.0: Python processors are now first-class, and that is how a streaming pipeline gets at the Hugging Face, LangChain and vector database libraries that only really exist in Python. He walks through the anatomy of a processor, a shelf of ones he wrote himself, and a live demo on his laptop.

Expect a Cloudera-flavoured talk, with a stack overview up front, but the bulk is processors and code you can copy from his GitHub.

## Why does a streaming tool need Python?

Because that is where the AI libraries are. Tim's pipelines ingest unstructured files, enterprise APIs and streams, then chunk, vectorise and push the data to models and vector stores. Doing that from Java was difficult; earlier Python support in NiFi was, in his word, kludgy: the script ran on its own outside the flow. NiFi 2.0 brings proper Python integration alongside JDK 21 support, which he describes as faster and leaner with better use of threads. The release goals also list JSON flow serialisation, a rules engine for development assistance, and running a process group as stateless.

The minimum for writing your own: Python 3.10 and JDK 21.

## What does a processor look like?

A boilerplate Python class. You import the NiFi API bits, point at the Java interface that bridges the two worlds, and declare processor details (version, description, tags) and property descriptors, which become the fields a user fills in the NiFi UI. His example wraps the IBM watsonx.ai SDK, so the properties are the prompt, the API key and the project ID.

The work happens in `transform(self, context, flowfile)`. The context gives access to properties and the environment; the flow file is whatever data arrived. You return a result with a relationship (success or failure), the contents, and any attributes.

His design tip is the most reusable idea in the talk: often you should not change the contents at all. Pass the flow file through untouched and add what you computed as attributes. It is fast, it keeps the pipeline's data intact, and you can decide later whether anything needs rewriting.

## Which processors did he build?

- **Extract company names** from text using Hugging Face, spaCy and PyTorch, returning all companies plus the first one in its own attribute. He chains it to a REST call for the stock symbol, then the stock price.
- **GTFS readers** for transit data (trip updates, vehicle positions, alerts), including a compound reader for feeds that return more than one type. In the demo it pulls vehicle positions for Halifax, Canada, and splits them into JSON rows.
- **WebVTT to text**, stripping timestamps and cue numbers from video captions before they go into a prompt or a vector store.
- **watsonx.ai inference** through IBM's official SDK.
- **System monitoring** with psutil, output as attributes.
- **Synthetic records** with Faker for demos and tests.
- **Wikipedia pages** as HTML or text, picked dynamically, for example for the company the extractor just found.

NiFi 2.0 also ships Python processors: Pinecone, ParseDocument and ChunkDocument, ConvertCSVtoExcel, DetectObjectInImage, PromptChatGPT, and PutChroma and QueryChroma.

## What does the demo pipeline do?

His Medium feed comes in through regular NiFi processors, then ParseDocument and ChunkDocument split the articles so they fit a vector store, and PutChroma stores them. A Slack-driven flow cleans incoming messages, queries the vector store, builds the prompt, calls the model through PromptChatGPT and posts the answer back to Slack and Kafka.

He adds a sensible caution about routing everything to an LLM. Some Slack questions are a database lookup or a REST call for the current stock price. "You got to be smart about how you use these models. Don't use them for things they're not designed for," Tim Spann said at Conf42 Python 2024.

## Who should watch?

Data engineers running NiFi who want AI steps in the flow without a sidecar service, and Python developers who would like their library to show up as a drag-and-drop box. He calls it the early days of Python processors and invites people to write and share their own.

## Related Conf42 talks

- Tim Spann on [modern data streaming apps](https://www.conf42.com/DevOps_2023_Tim_Spann_modern_data_streaming_apps) at Conf42 DevOps 2023.
- Tim Spann and David Kjerrumgaard on [the FLiPN stack for edge AI with Flink, NiFi and Pulsar](https://www.conf42.com/Internet_of_Things_IoT_2023_Tim_Spann_David_Kjerrumgaard_flipn_stack_edge_ai_flink_nifi_pulsar) at Conf42 IoT 2023.
- Tim Spann on [vector databases with Python](https://www.conf42.com/Python_2025_Tim_Spann_vector_databases_python) at Conf42 Python 2025.

[Watch Tim Spann's talk](https://www.conf42.com/Python_2024_Tim_Spann_apache_nifi_2_processors)

[Watch the talk on YouTube](https://youtu.be/awxzG7laWx4).

## Watch the talk

[Building Apache NiFi 2.0 Python Processors](https://www.conf42.com/Python_2024_Tim_Spann_apache_nifi_2_processors) at Conf42 Python 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

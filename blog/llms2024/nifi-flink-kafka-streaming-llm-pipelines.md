# Not every question deserves an LLM call, and NiFi decides which do

Conf42 Blog, 2026-12-15. https://www.conf42.com/blog/llms2024/nifi-flink-kafka-streaming-llm-pipelines

In short: Tim Spann (Cloudera) at Conf42 LLMs 2024 on streaming LLM pipelines with Apache NiFi, Kafka and Flink, from Slack questions to Flink SQL calling models.

If someone asks your chatbot for Amazon's current stock price, the cheapest answer does not involve a model at all. At Conf42 LLMs 2024, Tim Spann, Principal Developer Advocate at Cloudera, shows how to treat LLM calls as one step in a real-time streaming pipeline, built from Apache NiFi, Apache Kafka and Apache Flink, where the plumbing around the prompt matters as much as the model.

## Where does the model sit in the pipeline?

His framing: every LLM use case is the same loop. Get the prompt ready, send it to a model, get the results back, do something with them. The enrichment, cleanup and routing around that loop is where tools earn their keep, so you are not hand-writing glue for every source and model.

The models are deliberately interchangeable. In the talk he uses OpenAI's GPT-3.5, Mistral and Mixtral running in Ollama on his laptop, Google Gemma, models hosted on Hugging Face, watsonx and Cloudera, with Pinecone and Chroma as vector stores and a little LangChain inside some Python processors. Closed models may be the strongest; open ones keep data in-house. With NiFi he routes the same flow to four or five models and picks one per request, by price or by fit.

## What NiFi does around the prompt

NiFi supports hundreds of inputs: streams, REST endpoints, databases via CDC, files, social feeds, logs. Documents are parsed with Unstructured (HTML, Markdown, RSS, PDF, Word, Google Docs, RTF and plain text), plus a VTT parser he wrote himself, then chunked and vectorised. Kafka then fans the data out to whoever needs it without duplication or tight coupling, and can replicate a locked-down internal cluster to a public cloud one.

NiFi 2.0 brings proper Python integration, and he has written processors for it: extracting company names, Salesforce's BLIP for image captions, ResNet-50 for image classification (to drop problematic images before they go downstream), chunking, parsing, calling ChatGPT and working with vector stores.

The prompt pre-processor is the one to remember. A stock-price question gets parsed for company names, the symbol is looked up and a REST call fetches the price. "That is faster and cheaper than calling a language model, even on premise," Tim Spann said at Conf42 LLMs 2024.

## The Slack demo, step by step

The live demo answers questions in his meetup's Slack:

1. A NiFi processor listens for Slack events, stores each message in PostgreSQL and pushes it to a Kafka topic.
2. The flow extracts the fields it needs and drops its own replies, so the bot does not answer itself.
3. A Hugging Face model filters not-safe-for-work text; one of the test questions was caught here.
4. The cleaned question queries Pinecone, which holds his Medium articles, and the results go into a new prompt.
5. The prompt is formatted for the target model (Mixtral needs its own instruction format), sent, and the answer goes back to Kafka and to the Slack thread, with metadata such as model and token count.

Asked when the Conf42 LLM conference was, the bot answered April 11 with a link, because one of his Medium posts mentioned it.

NiFi's data provenance is his answer to opaque models: "I don't know what that black box LlM is doing, but I could tell you exactly what I did to prepare that prompt when I sent it", along with its size and what came back.

## Flink SQL that calls a model

The last trick runs on the Kafka topics. A Flink SQL query passes each message's text to a user-defined function that calls a REST endpoint hosted by NiFi. NiFi cleans the prompt, calls Gemma, keeps a copy in Kafka and returns the answer, which lands back in the query result. A materialised view publishes the results as a JSON REST endpoint. It came back quickly, even with all that round-tripping.

## Who should watch

Data engineers who already run Kafka or NiFi and want to bolt LLMs onto existing streams, and anyone building a Slack or Discord bot who would rather configure the plumbing than write it. It is demo-heavy and moves fast; he publishes the code and slides on GitHub.

## Related Conf42 talks

- Tim Spann on [building Apache NiFi 2.0 Python processors](https://www.conf42.com/Python_2024_Tim_Spann_apache_nifi_2_processors) at Conf42 Python 2024.
- Karin Wolok and Tim Spann on [NiFi, Kafka, RisingWave and Iceberg with stock data and LLMs](https://www.conf42.com/Python_2024_Karin_Wolok_Tim_Spann_nifi__kafka_risingwave_iceberg_llm).
- Ankit Virmani on [designing streaming data pipelines](https://www.conf42.com/Cloud_Native_2024_Ankit_Virmani_streaming_data_pipelines).

[Watch Tim Spann's talk](https://www.conf42.com/Large_Language_Models_LLMs_2024_Tim_Spann_generative_ai_streaming)

[Watch the talk on YouTube](https://youtu.be/Yeua8NlzQ3Y).

## Watch the talk

[Adding Generative AI to Real-Time Streaming Pipelines](https://www.conf42.com/Large_Language_Models_LLMs_2024_Tim_Spann_generative_ai_streaming) at Conf42 Large Language Models (LLMs) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

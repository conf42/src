# Write the LLM's output back to the vector DB, and keep it fresh in real time

Conf42 Blog, 2026-12-09. https://www.conf42.com/blog/prompt2024/generative-feedback-loop-supabase-weaviate

In short: Bobur Umurzokov (GlassFlow) at Conf42 Prompt Engineering 2024 on generative feedback loops that stream Supabase changes into Weaviate

Most RAG demos treat the vector database as a snapshot you load once. Bobur Umurzokov, Developer Relations Manager at GlassFlow and a Microsoft MVP for Azure AI services, used his Conf42 Prompt Engineering 2024 talk to argue for the opposite: a generative feedback loop, where the model's output is embedded and written back to the vector store, and every change in the source database flows through the loop within milliseconds.

It is a concept-plus-demo talk built on his employer's product, GlassFlow, with Supabase as the source and Weaviate as the destination. The pattern stands on its own; the tooling is one way to build it.

## What is a generative feedback loop?

A feedback loop uses current outputs to improve future results. A generative feedback loop (GFL) applies that to generative AI: take what the LLM generated, vectorise it, save it back to the vector database, and use it for future processing. Bobur Umurzokov said at Conf42 Prompt Engineering 2024: "the outputs become the inputs for the loop cycle."

He separates it from plain generative AI, which runs one way: input in, content out. A GFL keeps improving the output over time, which also makes it more complex, because you need a way to collect feedback and adjust. A code generator that loops with tests until the code improves is his short example.

## Where would you use one?

His use cases are all about data that changes:

- **Recommendations** that refine themselves as users click, browse and buy.
- **Real estate listings**, where price, availability and features (add a sofa, remove the fridge) change constantly and descriptions should stay current for search.
- **Job listings** that emphasise remote work or flexible hours when that is what candidates search for.
- **Travel itineraries** shaped by a user's past searches, and personalised viewing in the style of Netflix.

## Why does real time matter?

The architecture is a pipeline in the middle of the loop. Detect a change in a source (an API, files, a database), for example a new Airbnb listing. Ask OpenAI or another model to generate a description from the listing's attributes. Calculate embeddings for that generated text. Store them in the vector database. A user searching in plain language for a cozy apartment in Paris then gets current options, because the query is embedded and compared against a corpus that never went stale.

He positions GlassFlow as the pipeline layer: a serverless, Python-first platform where you write a transformation function and it scales without you running Kafka plus Flink. Sources include PostgreSQL, MongoDB, Google Pub/Sub and Amazon SQS, with destinations such as databases, BI tools and vector stores.

## The demo: Airbnb listings from Supabase to Weaviate

The demo uses Airbnb listing data for New York City and builds the pipeline in about 15 minutes:

1. **Weaviate Cloud**: create a cluster and an `AirbnbNYC`-style collection with OpenAI's text2vec vectoriser and `text-embedding-3-small`.
2. **GlassFlow**: create a pipeline with a webhook source, and a Python transformation whose `handler` function takes the Supabase row, asks OpenAI for a listing description, and builds the embeddings. Add the OpenAI dependency, then set a webhook sink pointing at the Weaviate cluster URL with the API key in the header.
3. **Supabase**: on the listings table, create a database webhook on insert events, with the GlassFlow pipeline access token in the header, and enable real-time on the table.

A Python script inserts 20 new listings in a batch. Each insert fires the webhook, GlassFlow enriches it, and the results land in Weaviate. In Weaviate's GraphQL console he runs a structured query (the five most-reviewed listings in Brooklyn), then a natural-language one, luxury apartment with a nice view, which returns matching listings with AI-generated summaries that were not in the original data. Change a listing's price in Supabase and the vector store reflects it immediately.

His sample questions show what the pattern is for: popular listings by area, budget-friendly places in Brooklyn under 100 US dollars with positive reviews, or a free-text search for a great view.

## Who should watch

Python developers and data engineers with a Supabase or PostgreSQL source of truth who want their vector store to keep up with it, and anyone whose RAG index goes stale between nightly reloads. Teams already doing change data capture into a vector store will mostly see a GlassFlow walkthrough.

## Related Conf42 talks

- SreenivasaRao Jagarlamudi on [AI workflows with Kafka](https://www.conf42.com/Prompt_Engineering_2024_SreenivasaRao_Jagarlamudi_ai_workflows_kafka) at the same event.
- Laura Ham on [building a search application with Weaviate](https://www.conf42.com/Machine_Learning_2022_Laura_Ham_build_search_application_vector_search_engine_weaviate) at Conf42 Machine Learning 2022.
- Zain Hasan on [vector databases](https://www.conf42.com/Machine_Learning_2023_Zain_Hasan_vector_databases) at Conf42 Machine Learning 2023.

[Watch Bobur Umurzokov's talk](https://www.conf42.com/Prompt_Engineering_2024_Bobur_Umurzokov_realtime_data_automation)

[Watch the talk on YouTube](https://youtu.be/mdh66-HwToY).

## Watch the talk

[Real-Time Data for Generative Feedback Loop (GFL) Automation](https://www.conf42.com/Prompt_Engineering_2024_Bobur_Umurzokov_realtime_data_automation) at Conf42 Prompt Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

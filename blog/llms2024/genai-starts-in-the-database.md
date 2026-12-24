# Your GenAI app is still an app, and it still needs a database

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/llms2024/genai-starts-in-the-database

In short: Akanksha Sheoran (AWS) at Conf42 Large Language Models (LLMs) 2024 on why business data, not the foundation model, decides whether GenAI pays off

Everyone has access to roughly the same foundation models, so the model is not your moat. At Conf42 Large Language Models (LLMs) 2024, Akanksha Sheoran, Principal Data Lead at AWS for the UK public sector, argued that the part of a GenAI project that decides whether it is useful sits below the waterline: storage, operational databases, pipelines and governance.

It is an introductory, architecture-level talk with an AWS flavour, aimed at teams that have picked an LLM and are only now asking where the context is supposed to come from.

## Why is the model the easy part?

Sheoran uses an iceberg: the GenAI application is the visible tip, and underneath sit a storage layer, purpose-built databases (document, graph, vector-enabled), data integration in batch or streaming, and governance for quality, privacy and security. Most customers she meets focus on the tip. "Genai applications are still applications, and like any other application, you need a database underneath it," Akanksha Sheoran said at Conf42 Large Language Models (LLMs) 2024.

Her point about differentiation is blunt. Off-the-shelf models are on marketplaces and GitHub for anyone to download. "So data is the difference between the generic genai application and those that know your business and your customer deeply." She has watched teams bolt a foundation model onto nothing and see little benefit, while teams that worked backwards from their own data got applications that actually served customers. Using your data does not mean training your own model either: most organisations will fine-tune or, more often, retrieve.

## The numbers she leans on

She cites Goldman Sachs forecasting a 7 trillion dollar increase in global GDP from generative AI, and a McKinsey report warning that companies which cannot harmonise and give access to their data will not be able to fine-tune or fully use GenAI. From a survey of chief data officers: 93% said data strategy is crucial to making generative AI custom to their business, and 37% named the lack of the right data foundation as one of their top challenges. Her checklist for that foundation is short: data that is up to date, complete, accurate, discoverable and available.

## A RAG request, step by step

The most useful section walks the end-user critical path of a retrieval-augmented generation request in nine steps:

1. The user asks the application a question.
2. The application loads the relevant prompt template.
3. It checks the conversation history store so the user can pick up where they left off.
4. It queries profile or situational data, for example the order a customer wants to return.
5. It turns the question into embeddings with the model.
6. It runs a nearest-neighbour search over the vector store.
7. It sends the assembled prompt to the LLM.
8. It updates the conversation state and history.
9. It returns the answer.

Off the critical path sit ingestion, batch and stream processing, and the pipelines that keep the vector store and the warehouses fresh. Count the steps that are a database call: most of them. Her travel example makes the same point. A personalised itinerary joins customer profile data (past trips, hotel preferences, family members' ages) with flights, hotel inventory and promotions, and how fast you can reach and secure those datasets decides how good the answer is.

## Keep the vectors next to the data

After a gentle primer on embeddings (cat sits near kitten, dog near puppy; semantic search turning "bright colour golf shoes" into a precise query), she makes the architectural case. Customers told AWS they wanted vector search inside the databases they already run, so it is available in Amazon OpenSearch, Aurora PostgreSQL, RDS for PostgreSQL, Neptune and DocumentDB, with DynamoDB reachable through zero-ETL. Storing vectors with the business data means no sync jobs and no extra silo. She closes with AWS's unify, modernise, innovate flywheel, which she says you can enter at any point, plus pointers to the Generative AI Innovation Center and hands-on workshops.

## Who should watch

Architects and data leads who need to explain to a steering committee why the GenAI budget includes database work. Engineers who already run RAG in production will find the material familiar; the nine-step walkthrough is still a handy checklist for where latency and stale data come from.

## Related Conf42 talks

- Samuel Baruffi on [AWS vector stores and Bedrock knowledge bases for RAG](https://www.conf42.com/Large_Language_Models_LLMs_2024_Samuel_Baruffi_aws_empowered_rag), the hands-on companion at the same event.
- Stephen Batifol on [how vector databases work](https://www.conf42.com/Machine_Learning_2024_Stephen_Batifol_vector_databases_work) at Conf42 Machine Learning 2024.
- Tamara Janina Fingerlin on [building a GenAI pipeline](https://www.conf42.com/Machine_Learning_2024_Tamara_Janina_Fingerlin_a_genai_pipeline) at Conf42 Machine Learning 2024.

[Watch Akanksha Sheoran's talk](https://www.conf42.com/Large_Language_Models_LLMs_2024_Akanksha_Sheoran_growth_Innovation_data)

[Watch the talk on YouTube](https://youtu.be/mQOu7UaUT1k).

## Watch the talk

[Unleash the Power of GenAI: Generate Growth and Innovation with Data](https://www.conf42.com/Large_Language_Models_LLMs_2024_Akanksha_Sheoran_growth_Innovation_data) at Conf42 Large Language Models (LLMs) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

# SuperDuperDB wants your models to live next to your rows

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/python2024/superduperdb-ai-inside-your-database

In short: Duncan Blythe (SuperDuperDB) at Conf42 Python 2024 on running AI models, listeners and vector search inside your existing database, without moving data

Most AI architectures start with a database and then copy its contents into a pipeline, a feature store and a vector database, each with its own sync job. At Conf42 Python 2024, Duncan Blythe, Founder and CTO of SuperDuperDB, pitches the opposite: wrap the database you already have, install models into it, and let the outputs and the vector index live alongside the data. The talk closes with a demo that makes a video searchable in plain English from a Jupyter notebook.

It is a talk about the speaker's own open source project (Apache 2.0 on GitHub), so expect a product walkthrough, but a code-heavy one.

## What problem is it attacking?

Duncan's diagnosis is that data and AI live in separate silos. Getting AI into production means duplicating data across locations, building ETL and MLOps pipelines, and bolting on specialised vector databases, which in his view only make the graph of tools worse. "With super Duper DB, you're able to build AI without moving data," Duncan Blythe said at Conf42 Python 2024. "AI" here covers LLMs and generative models, classic machine learning, and custom workflows combining them.

## How is it built?

SuperDuperDB is a Python package and a deployment system at the same time. Under the `db` object you get three stores: the data backend (your existing database), a metadata store and an artifact store for model data. Work runs on a scalable scheduler built on Ray, fed either by developer requests or by a change data capture daemon listening for new data. An optional vector search component plugs into the query API.

## What does the code look like?

The API is small and consistent:

- **Connect** by wrapping your database URI; queries against MongoDB look like ordinary PyMongo queries, and SQL backends work through the Ibis library once you define a schema and table.
- **Encoders** define custom data types; his example is an MP3 type that pickles bytes.
- **Models** are generalised computations, not only PyTorch or Hugging Face models: a regex that extracts URLs counts, so does a spaCy pipeline for named entity recognition, so does custom API request logic. No pre-built integration is needed; you bring the library.
- **predict_in_db** runs a model over a selected key, saves the outputs back into the database.
- **Listeners** make that automatic: wrap a model in a listener on a query, and new data matching the query gets processed as it arrives.
- **Vector indexes** wrap a listener, which keeps them up to date, and make the selected data searchable.
- **Stacks** combine components, can be parameterised into a higher-level app with free variables, and export to a JSON-serialised format with references to artifacts.

Models are declared with the dataclass decorator, which also gives a tidy path to exposing them over a REST API.

## Can it really search a video in a few lines?

The demo is the convincing part. Duncan inserts a video into a MongoDB collection by its URI; the system downloads and caches it. A custom model built with OpenCV subsamples frames and saves them back to the database. Two components of OpenAI's self-hostable CLIP model, one visual and one textual, are wrapped in a multimodal vector index, so frames can be searched by text or by image. A query for elephants in the woods returns documents with timestamps, which point straight to the elephant. A search for a playing monkey works too, proving the first result was not a fluke.

The use case he picks is telling: sensitive recordings you would rather not send to an externally hosted API. Everything in the demo runs in your own deployment.

## Who should watch?

Python developers who keep writing glue code between a database and a model server, and teams weighing whether a separate vector database is worth another moving part. If you need a managed, battle-tested platform, judge the project by its current state on GitHub, not by a demo. The pattern of listeners on queries and indexes on listeners is worth knowing either way.

## Related Conf42 talks

- Zain Hasan on [vector databases](https://www.conf42.com/Machine_Learning_2023_Zain_Hasan_vector_databases) at Conf42 Machine Learning 2023.
- Daniel Svonava on [VectorOps for embedding-powered apps](https://www.conf42.com/Machine_Learning_2023_Daniel_Svonava_vector_ops_embeddingpowered_apps) at Conf42 Machine Learning 2023.
- Tim Spann on [vector databases with Python](https://www.conf42.com/Python_2025_Tim_Spann_vector_databases_python) at Conf42 Python 2025.

[Watch Duncan Blythe's talk](https://www.conf42.com/Python_2024_Duncan_Blythe_superduperdb_database)

[Watch the talk on YouTube](https://youtu.be/SA38b0-Pfl0).

## Watch the talk

[SuperDuperDB: Bring AI to your favourite database! Integrate, train and manage any AI models and APIs directly with your database and your data](https://www.conf42.com/Python_2024_Duncan_Blythe_superduperdb_database) at Conf42 Python 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

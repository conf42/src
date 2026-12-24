# Stock ticks from Python to Kafka to Iceberg on a laptop

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/python2024/stock-ticks-python-kafka-iceberg-risingwave

In short: Karin Wolok (Project Elevate) and Tim Spann (Cloudera) at Conf42 Python 2024 on stream processing with RisingWave, Kafka, NiFi and Iceberg

Getting stock prices into Kafka from Python takes a producer, a key and a send. Getting them into an Apache Iceberg table takes PyIceberg and a SQLite catalog on your laptop. At Conf42 Python 2024, Karin Wolok of Project Elevate and Tim Spann, Principal Developer Advocate at Cloudera, split a talk in two: a primer on stream processing with RisingWave, then a demo of Python feeding Kafka, Iceberg and Apache NiFi with live market data.

Honest scope: the title promises an LLM generating predictions, and the talk does not get there. What it delivers is the plumbing that would feed one, plus a good conceptual overview for anyone new to streaming.

## What is stream processing, and what can you query?

Karin Wolok starts from first principles. Streaming ingestion (Kafka, Redpanda, Pulsar, Amazon Kinesis) brings events in as they happen instead of in batches; stream processing transforms and computes on that data while it is in flight, before it is stored. The query types she walks through, each with an example:

- **Filtering**: pick log entries with errors that need immediate attention.
- **Aggregation**: average temperature over the last ten minutes of a sensor stream.
- **Joining streams**: combine click data with product data to understand behaviour.
- **Windowing**: total sales for each hour of the day over a week.
- **Pattern recognition**: a series of failed logins flagged as a possible breach.
- **Stateful processing**: track user sessions and detect when one goes idle.

Her point about why it matters is the one most streaming intros skip. As Karin Wolok said at Conf42 Python 2024: "The capabilities of what you can do with real time analytics go way beyond dashboards." Her example is LinkedIn telling you who viewed your profile so you can act on it: real-time insight handed to the end user, sometimes as a premium feature.

## Where does RisingWave fit?

RisingWave is an open source, distributed SQL stream processing database written in Rust. It reads from streaming sources, runs incremental computations, keeps materialized views updated as data arrives, and can store results itself or send them downstream. Storage and compute are separate and scale independently. Its pitch for newcomers is the learning curve: it speaks SQL and is Postgres compatible, so you do not need to learn a big new framework first. The architecture has a serving layer that parses and plans SQL, a processing layer, a metadata service coordinating the nodes, and a storage layer on object storage such as S3. Use cases: streaming ETL, real-time analytics and event-driven applications.

## How much Python does the pipeline need?

Tim Spann's half answers that with code. His framing for generative AI: models, large or small, need a lot of data, and Python plus NiFi gets that data cleaned and into the pipeline, whether it lands in a model, a vector store or a Kafka topic that RisingWave then reads. As Tim Spann said at Conf42 Python 2024, "a lot of it's enabled by Python."

The demos, with code in his GitHub repositories (PaK-Stocks and FLaNK-Py-Stocks):

- Pull quotes with the `yfinance` library, send each record to Kafka with a simple producer pointed at a broker running in Docker, and every 1,000 records append a batch to an Iceberg table through PyIceberg with a SQLite-backed catalog. Not for production, he notes, but you can learn the whole stack on a laptop without paying for S3.
- Inspect the resulting Parquet files with the Parquet command-line tools, no query engine needed.
- Stream trades from the Finnhub WebSocket API straight into Kafka, which he calls amazingly fast.

Iceberg is the part he is most enthusiastic about: a table format usually on Parquet whose metadata lets any engine read the same tables, and supports appends, schema changes and time travel, so you can ask what the data looked like two days ago.

## NiFi as the glue

The last demo is a NiFi flow driven from Slack. Ask for the current IBM stock price in a channel; a listener pushes the message to Kafka, a Python processor extracts the company name, Alpha Vantage turns it into a ticker symbol, Twelve Data returns the price, another Python processor fetches the company's Wikipedia page, and the answer goes back to Slack. NiFi, which started at the NSA in 2006 and became a top-level Apache project in 2015, contributes provenance (you can always show how a record got loaded) and prebuilt components for the boilerplate, leaving Python for the complex parts. His deeper look at NiFi's Python processors is a separate talk at the same event.

## Who should watch

Python developers who keep hearing Kafka, Iceberg and stream processing in the same sentence and want one session that shows how they connect. Skip it if you came for LLM-driven stock predictions.

## Related Conf42 talks

- Tim Spann on [Apache NiFi 2 Python processors](https://www.conf42.com/Python_2024_Tim_Spann_apache_nifi_2_processors) at Conf42 Python 2024.
- Tim Spann on [generative AI and streaming](https://www.conf42.com/Large_Language_Models_LLMs_2024_Tim_Spann_generative_ai_streaming) at Conf42 Large Language Models 2024.
- Ankit Virmani on [streaming data pipelines](https://www.conf42.com/Cloud_Native_2024_Ankit_Virmani_streaming_data_pipelines) at Conf42 Cloud Native 2024.

[Watch Karin Wolok and Tim Spann's talk](https://www.conf42.com/Python_2024_Karin_Wolok_Tim_Spann_nifi__kafka_risingwave_iceberg_llm)

[Watch the talk on YouTube](https://youtu.be/FD16_oZ65Ug).

## Watch the talk

[Using Apache NiFi, Apache Kafka, RisingWave, and Apache Iceberg with Stock Data and LLM](https://www.conf42.com/Python_2024_Karin_Wolok_Tim_Spann_nifi__kafka_risingwave_iceberg_llm) at Conf42 Python 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

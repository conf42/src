# Python processors in Apache NiFi, with Iceberg and Snowflake behind

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/python2025/python-in-apache-nifi-iceberg-snowflake

In short: At Conf42 Python 2025, Snowflake's Tim Spann runs Python inside Apache NiFi flows, explains Apache Iceberg and pushes live transit and flight data to Snowflake.

Tim Spann, a solutions engineer at Snowflake, used his Conf42 Python 2025 talk to show Python doing real work inside data pipelines: as custom processors in Apache NiFi, as Snowpark code pushed into Snowflake, and as the glue around Apache Iceberg tables. The demo pulls live Boston transit data and nearby aircraft positions, converts and enriches them, and ships them to Snowflake, Slack and S3.

Tim works for Snowflake and says so, so Snowflake features get airtime. Most of the talk, though, is about open-source tools: NiFi, Iceberg, Polaris and Streamlit.

## Three kinds of data, three kinds of pain

He sorts data the way most pipelines meet it. Semi-structured data, such as OpenAQ air-quality feeds in JSON, XML, Avro, Parquet, ORC or, in his demo, Protobuf, has hierarchy and arrays that are a pain in SQL. Unstructured data (PDFs, Word documents, images, audio, email) used to be parked next to a search engine; now Python libraries can extract text, turn a document into Markdown and feed it to RAG or other AI work. Structured data sits in tables and flat files and is the easy part.

## Why Iceberg keeps coming up

His pitch for Apache Iceberg is a list of things that used to hurt. Schema evolution as data changes. Time travel, for when you deleted something you shouldn't have. Hidden partitioning managed through metadata instead of Hive-era directory trees. Rollback, and compaction to fix the sparse small files that appending to object storage creates, which he compares to defragging an old hard drive.

Many engines read it, including Flink, PyIceberg, Trino and Snowflake, and catalogs include the newer Apache Polaris and the longer-running Nessie. You can write to Iceberg from NiFi processors or by saving a Snowpark DataFrame as a table.

## NiFi now runs your Python inside the flow

The headline for Python developers is that NiFi 2 runs Python as first-class processors, not as a shelled-out script. Tim has written a batch of them: extracting company names from text with spaCy, Hugging Face models and PyTorch; captioning images with Salesforce BLIP; classifying images with ResNet-50; scoring uploaded images for safety; detecting facial emotions; and geocoding addresses with Nominatim from OpenStreetMap, which he rates the best of the free options he tried.

Around that Python, NiFi supplies the boring guarantees: buffering with back pressure so a slow sink doesn't lose data, and provenance that records what happened to every record.

## The demo: buses and planes

A custom Python processor fetches GTFS real-time data, which is Protobuf, from the Boston transit system, validates it and returns JSON. NiFi splits it into records, routes the odd multi-carriage entries separately, extracts fields with JSONPath, adds timestamps and uses a QueryRecord processor with SQL to reshape it, then joins route details from a database.

A second flow reads ADS-B transponder data for planes near his house, filters it, pushes it to Snowflake, posts updates to Slack until the free Slack plan complains, and lands copies in S3. His cat, Mr. Splunk, makes a cameo.

## Who should watch

Data engineers who know Python but think of NiFi as a Java GUI tool should watch the processor section. Teams weighing Iceberg get a quick feature tour. If you already run NiFi 2 with Python processors, this is a tour of familiar ground.

## Related Conf42 talks

- [Tim Spann: Building Apache NiFi 2.0 Python Processors](https://www.conf42.com/Python_2024_Tim_Spann_apache_nifi_2_processors), the deeper dive into writing them.
- [Karin Wolok and Tim Spann on NiFi, Kafka, RisingWave and Iceberg with stock data and LLMs](https://www.conf42.com/Python_2024_Karin_Wolok_Tim_Spann_nifi__kafka_risingwave_iceberg_llm), a streaming variation.
- [Satish Mane and Rajeev Jaiiswal: Build cloud native open format data lakehouse](https://www.conf42.com/Cloud_Native_2023_Satish_Mane_Rajeev_Jaiiswal_build_open_format_data_lakehouse), for the table-format side.

[Watch Tim Spann's talk](https://www.conf42.com/Python_2025_Tim_Spann_vector_databases_python)

[Watch the talk on YouTube](https://youtu.be/JBkUFqwzN-Y).

## Watch the talk

[Unlocking Your Data's Potential with Python](https://www.conf42.com/Python_2025_Tim_Spann_vector_databases_python) at Conf42 Python 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

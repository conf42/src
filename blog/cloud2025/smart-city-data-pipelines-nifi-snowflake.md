# Smart city data is messy, and NiFi is how Tim Spann tames it

Conf42 Blog, 2026-12-05. https://www.conf42.com/blog/cloud2025/smart-city-data-pipelines-nifi-snowflake

In short: Tim Spann of Snowflake at Conf42 Cloud Native 2025 pipes transit, traffic and sensor feeds through Apache NiFi into Snowflake and Iceberg, with a live TRANSCOM demo.

A smart city is mostly a data integration problem with traffic lights attached. At Conf42 Cloud Native 2025, Tim Spann, senior solutions engineer at Snowflake, showed how he pulls city feeds in every format imaginable (GTFS transit protobufs, XML RSS, JSON sensors, camera images) through Apache NiFi into Snowflake and Apache Iceberg tables, then queries them with Cortex AI.

If you have seen Tim at Conf42 before, you know the format: a fast tour of the stack, then a live NiFi demo recorded on a Sunday with a running bet on whether the demo survives. It does.

## Every format, all at once

The opening is a census of city data. Transit systems publish GTFS, a binary format built on Google protocol buffers, and the Mobility Data folks keep a consistent list of feeds worldwide, so you could automate grabbing every transit system on the planet. Air quality comes from OpenAQ. Traffic arrives as JSON, regulations as email and documents, and street cameras supply images and video that can answer questions like whether buses are late because of double parking.

Tim's point is that semi-structured and unstructured data has to land somewhere it can be queried. Snowflake's variant type takes the odd stuff raw; structured tables, hybrid tables for transactional work and Iceberg tables for sharing across systems take the rest. Data can arrive via Kafka into Snowpipe, through Snowpark in Python, Java or Scala, or straight from NiFi.

## Why NiFi does the boring parts

NiFi gets the longest section, and Tim is openly a fan. The features that matter for city feeds are guaranteed delivery, buffering with back pressure, prioritised queues, per-flow control of latency and throughput, and full data provenance: every flow file's history and metadata, viewable in the UI. He notes NiFi originated at the NSA and has been in mission-critical use for years, and that NiFi 2.0 improved Python support for writing processors.

His own Python processors are the fun part: one extracts company names from documents with spaCy, one captions images with Salesforce's BLIP model, one classifies images with ResNet-50, and one turns addresses into latitude and longitude with Nominatim. Location is everything in a city.

## The demo: TRANSCOM to a Streamlit map

The live demo uses TRANSCOM, the coalition that handles traffic events across New York, New Jersey and Connecticut. NiFi polls the HTTP feed, converts the XML RSS into JSON, splits it into records, adds a timestamp and a unique ID, parses a point field into separate latitude and longitude, and loads the result into Snowflake. A Streamlit app then maps problem spots (lots in Manhattan, no surprise), and Cortex AI answers questions over the event descriptions for RAG-style lookups.

A second flow handles Irish Rail transit data: a large file of zip archives, uncompressed, split, given primary keys and loaded into lookup tables, with no hard-coded schema beyond the keys.

## Who should watch

Data engineers who have to integrate many public feeds, anyone considering NiFi for ingestion, and teams building on Snowflake or Iceberg. If you need a deep look at Cortex internals, Tim covers it at the overview level. NiFi runs as a Java app or in Docker if you want to follow along.

## Related Conf42 talks

- Tim's [Building Apache NiFi 2.0 Python Processors](https://www.conf42.com/Python_2024_Tim_Spann_apache_nifi_2_processors) shows how processors like his BLIP captioner are made.
- Mayur Bhandari's [Building Resilient Smart City Platforms](https://www.conf42.com/Platform_Engineering_2025_Mayur_Bhandari_smart_city_urban) takes the platform engineering view of the same problem.
- Karan Singh's [Edge-to-Core Machine Learning and Data Pipeline on Kubernetes for Smart City use case](https://www.conf42.com/Machine_Learning_2022_Karan_Singh_edgetocore_data_pipeline_kubernetes_smart_city) runs the pipeline on Kubernetes.

[Watch Tim Spann's talk](https://www.conf42.com/Cloud_Native_2025_Tim_Spann_smart_cities_datadriven_automation)

[Watch the talk on YouTube](https://youtu.be/yqHKnP8-D2g).

## Watch the talk

[Smart Cities Unleashed](https://www.conf42.com/Cloud_Native_2025_Tim_Spann_smart_cities_datadriven_automation) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

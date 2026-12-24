# When a threshold can't see the fault, an LSTM autoencoder can

Conf42 Blog, 2026-12-13. https://www.conf42.com/blog/ml2024/lstm-autoencoder-anomalies-quix-influxdb

In short: Anais Dotis-Georgiou (InfluxData) at Conf42 Machine Learning 2024 on IIoT anomaly detection with HiveMQ, Quix, Hugging Face and InfluxDB 3.0

A failing machine that spikes is easy; a failing machine that keeps its rhythm and stays inside the usual standard deviation is the one that ruins your week. Anais Dotis-Georgiou, Developer Advocate at InfluxData, used her [Conf42 Machine Learning 2024](https://www.conf42.com/Machine_Learning_2024_Anais_DotisGeorgiou_quix_hugging_face) talk to build an end-to-end industrial IoT pipeline for exactly that case: robot sensor data over MQTT through HiveMQ, streamed by Quix into InfluxDB 3.0, scored by a Keras LSTM autoencoder served from Hugging Face, and alerted on in Grafana.

It is a vendor DevRel talk, and it says so, but the architecture is mix-and-match and the whole thing is a containerised example on GitHub you can run on free tiers. One note on scope: the abstract promises Holt-Winters forecasting too, but the talk itself covers only the anomaly detection half.

## What does a time series database need to do?

She grounds the talk in time series basics. Metrics arrive at regular intervals; events, like a machine fault or a heart attack, do not, though aggregation turns any event into a metric (faults per day). A time series database must store timestamped data queryable in time order, absorb high write throughput (an industrial vibration sensor can produce 10,000 points a second), query efficiently over long ranges, and scale horizontally.

InfluxDB 3.0 is a rewrite of the storage engine on the Apache stack: DataFusion for query execution, Arrow in memory, Parquet on disk. The two motivations she names are near-unlimited cardinality, so you stop agonising over tags versus fields, and interoperability with ML and BI tools, Tableau included, through Arrow Flight and ODBC/JDBC drivers.

## How does the data get from robot to database?

The scenario is a fictional Packing Co with three packaging robots, one of which periodically fails and needs a manual reset. A simulator spins up a thread per robot, each with its own HiveMQ connection, and publishes JSON with metadata (machine ID, barcode, provider) and readings for temperature, load, power and vibration to topics like machine/machine1. She covers the Python paho client, including a tip: HiveMQ's public broker accepts insecure connections, handy for testing, while HiveMQ Cloud requires TLS and credentials.

Quix, which runs Kafka under the hood behind Python plugins and a UI, subscribes with the machine/# wildcard, parses the payload onto a stream, and writes raw data to a machine_data table in InfluxDB. A source plugin reads it back, runs it through the model, and writes scores to an ml_results table for Grafana.

## Why an autoencoder and not a threshold?

Because in the real world anomalous data can be seasonal too. An autoencoder learns normal patterns without labels; "auto encoders were actually originally used for image compression, but it was found out that they work great for time series anomaly detection," Anais Dotis-Georgiou said at Conf42 Machine Learning 2024.

She explains the Keras architecture with a robot-learning-a-dance analogy (she's a dancer). An LSTM layer with 16 units memorises the broad moves, a 4-unit layer keeps the key moments, a repeat vector and mirrored LSTM layers rebuild the sequence, and a time-distributed dense layer sharpens each step. Score new data by reconstruction error: the model rebuilds normal data well, so high mean squared error means something is off.

## How do you get the model out of the notebook?

Her framing of the real bottleneck: data scientists live in Jupyter and Keras, production lives elsewhere, and great models take forever to ship. Hugging Face acts as the model repository, Quix has a native Hugging Face plugin, so data scientists push models and data engineers wire them in with incremental testing. In the demo you can inject anomalies live and watch them come out tagged, with an MSE percentage, and Grafana alerting fires when enough anomalous points land in a window.

Next steps she sketches include labelling the anomaly type (bad bearings, shaky belts, unexpected load), LLMs for protocol conversion and natural language interfaces, encoding expert troubleshooting knowledge, and self-defined digital twins.

## Who should watch

IIoT and data engineers building their first streaming ML pipeline, and data scientists who want a clear mental model of LSTM autoencoders for time series. If you already run model serving in production, the architecture walk-through is the part worth your time.

## Related Conf42 talks

- Anais Dotis-Georgiou on [an IoT monitoring app with InfluxDB, Flask and edge-to-cloud replication](https://www.conf42.com/Python_2023_Anais_DotisGeorgiou_iot_monitoring_app_influxdb_flask_edge_cloud_replication) at Conf42 Python 2023.
- Anais Dotis-Georgiou on [Apache Arrow Flight and InfluxDB](https://www.conf42.com/Python_2024_Anais_DotisGeorgiou_apache_flight_influxdb) at Conf42 Python 2024.
- Yoav Nordmann on [anomaly detection with Apache Pinot and ThirdEye](https://www.conf42.com/Cloud_Native_2023_Yoav_Nordmann_anomaly_detection_apache_pinot_thirdeye) at Conf42 Cloud Native 2023.

[Watch the talk on YouTube](https://youtu.be/sHOtzylG3zo).

## Watch the talk

[Using Quix, Hugging Face, and InfluxDB for Anomaly Detection and Forecasting](https://www.conf42.com/Machine_Learning_2024_Anais_DotisGeorgiou_quix_hugging_face) at Conf42 Machine Learning 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

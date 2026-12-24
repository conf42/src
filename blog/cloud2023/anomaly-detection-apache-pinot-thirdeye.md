# A string parsed as a long cost $10,000 and nobody noticed for 12 hours

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/cloud2023/anomaly-detection-apache-pinot-thirdeye

In short: Yoav Nordmann (Tikal Knowledge) at Conf42 Cloud Native 2023 on catching data anomalies in minutes with Apache Pinot and StarTree ThirdEye

One new field, one wrong data type, one phone model. At Conf42 Cloud Native 2023, Yoav Nordmann, a tech lead and group leader at Tikal Knowledge, opens with an ad tech incident: a parameter sent as a string and parsed as a long, only for one iPhone model, in a pipeline handling a million events per second. The talk is about making sure that kind of silent data break shows up in minutes, using Apache Pinot as the fast store and StarTree ThirdEye on top for anomaly detection and root cause analysis.

## Why do data anomalies go unnoticed?

The cost of the original bug is the hook. "Needless to say, that this problem went unrecognized for 12 hours, after which we lost about $10,000 of billing data," Yoav Nordmann said at Conf42 Cloud Native 2023. Five days of work to recover it went nowhere.

Nordmann describes the usual fate of a data issue as a black hole. Most issues are never noticed. Some are noticed but nobody finds the root cause, so they come back. Only a few get both found and fixed. His goals are to remove the black hole, cut time to detect, and cut time to resolution. A second example from the same company: one user's daily bulk download slowed everyone else's queries, and the team learned about it a day later, when a batch job finally parsed the previous day's latency logs.

## Why does the store matter as much as the detector?

ThirdEye is an anomaly detection, monitoring and interactive root-cause analysis platform, and it queries its data source constantly, so that source has to answer in under a second. That source is Apache Pinot, a real-time distributed OLAP datastore.

Nordmann explains the problem Pinot solves with slice and dice. Three dimensions give 7 combinations, five give 31, seven give 127, and real data has many more. Keep data raw and you get flexibility but high latency; pre-aggregate or cube it and you get speed but lose flexibility. Pinot aims for the middle, between joined and aggregated data, through pluggable indexes: inverted, forward, range, text, JSON, geospatial, timestamp, Bloom filters and the star-tree index.

Its credentials come from LinkedIn, where it started as an internal analytics database and grew to serve user-facing analytics. The LinkedIn figures he quotes, about a year old at the time: 200,000+ queries per second, a peak ingestion rate of over 1 million events per second, and over 20 billion records scanned per second.

On licensing: Pinot is open source. ThirdEye comes from StarTree, which offers both as SaaS, under a community license that lets you use it freely but not resell it as a SaaS product.

## How does ThirdEye define an anomaly?

Three layers. An alert template is detection boilerplate (create an anomaly if a metric exceeds a maximum). An alert fills it in (revenue above 20,000, checked hourly). An anomaly is what the pipeline finds (revenue was 30,000 on a given Thursday between 9pm and 10pm). Detectors include threshold, mean-variance, percentage and absolute change rules, plus a proprietary Holt-Winters rule in the commercial edition; you can plug in your own.

Root cause analysis compares the anomalous period with a baseline as a heat map, deep red for big drops and intense blue for big rises, with top contributors listed. Subscription groups push anomalies to email, Slack or a webhook. And for the skeptic's question, what if the baseline was a holiday, you record events (holidays, releases) so they show up in the analysis.

## What does the demo show?

A K3s cluster on his laptop running Kafka, Pinot and ThirdEye from StarTree's quick start. Telegraf sends the laptop's CPU metrics to Kafka; a real-time Pinot table ingests them, over 10,000 rows and growing every few seconds. In ThirdEye, an alert using the StarTree threshold template sums system CPU usage against a threshold of 170, evaluated every minute, which is the shortest interval ThirdEye supports. He opens a live anomaly, compares it against a baseline, marks one as not an anomaly (the count drops from 16 to 15) and shows the merge settings that fold nearby anomalies into one.

## Who should watch

Data engineers who have shipped a schema change and found out from finance. The demo is small, one laptop's CPU, so treat it as a tour of the concepts rather than a benchmark.

## Related Conf42 talks

- Mark Needham on [a real-time analytics dashboard with Streamlit, Apache Pinot and Apache Kafka](https://www.conf42.com/Python_2022_Mark_Needham_realtime_analytics_dashboard_streamlit_apache_pinot_apache_kafka) at Conf42 Python 2022.
- Ron Lyle Dagdag on [anomaly detection for JavaScript apps](https://www.conf42.com/JavaScript_2021_Ron_Lyle_Dagdag_Spidey_Senses_Anomaly_detection) at Conf42 JavaScript 2021.
- Anais Dotis-Georgiou on [anomaly detection and forecasting with Quix, Hugging Face and InfluxDB](https://www.conf42.com/Machine_Learning_2024_Anais_DotisGeorgiou_quix_hugging_face) at Conf42 Machine Learning 2024.

[Watch Yoav Nordmann's talk](https://www.conf42.com/Cloud_Native_2023_Yoav_Nordmann_anomaly_detection_apache_pinot_thirdeye)

[Watch the talk on YouTube](https://youtu.be/45MJYw_iDMg).

## Watch the talk

[Anomaly Detection with Apache Pinot & ThirdEye](https://www.conf42.com/Cloud_Native_2023_Yoav_Nordmann_anomaly_detection_apache_pinot_thirdeye) at Conf42 Cloud Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

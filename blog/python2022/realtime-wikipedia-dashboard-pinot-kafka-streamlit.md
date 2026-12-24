# A live Wikipedia edits dashboard in Python, Kafka and Pinot

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/python2022/realtime-wikipedia-dashboard-pinot-kafka-streamlit

In short: Mark Needham (StarTree) at Conf42 Python 2022 on building an auto-refreshing analytics dashboard with Streamlit, Apache Pinot and Apache Kafka

Real-time, user-facing analytics sounds like a platform team's six-month project. At Conf42 Python 2022, Mark Needham, Developer Relations Engineer at StarTree, built one in a single demo: the Wikimedia recent changes feed streamed into Apache Kafka, ingested into Apache Pinot, and queried by a Streamlit app that refreshes every 5 seconds. Almost every piece of glue is a Python library.

It is a demo-led talk with the code on GitHub (mneedham/pinot-wiki), so you can follow along afterwards.

## What does user-facing analytics actually require?

He starts from Gartner's definition of real-time analytics, logic and math applied to data for making better decisions quickly, then adds the user-facing part: giving analytical queries to end users, not just internal analysts. That means two things at once. Data must be queryable as soon as it arrives, and queries must come back in milliseconds while lots of users run them concurrently.

His examples are familiar. The Uber Eats restaurant manager dashboard shows missed orders, inaccurate orders and downtime that need attention now. LinkedIn runs three flavours: the member-facing who-viewed-your-profile page, a recruiter dashboard, and internal product and BI tools.

## The pipeline, piece by piece

- **Source:** Wikimedia publishes every change to its properties over HTTP using server-sent events. A Python script reads it with requests and an SSE client.
- **Kafka:** the same script, wrapped in a while-true loop to reconnect on drops, pushes each event onto a Wikipedia events topic with a Kafka producer and flushes every hundred messages.
- **Pinot:** a schema defines dimension fields (id, wiki, user and so on) and a timestamp column; a real-time table points at the Kafka topic. Segments are set to 1,000 records, which he notes is far smaller than production but good for a demo.
- **Streamlit:** a script that queries Pinot through its Python client, loads results into a data frame and draws Plotly charts.

Everything runs locally from a Docker Compose file: ZooKeeper, Kafka, and the Pinot controller, broker and server.

## What the dashboard showed

Within minutes the overview counted around 2,000 changes in the last minute by 398 users across 61 domains. Bots made 27% of changes, humans 73%, and one top editor had made 548 changes in roughly seven minutes. The surprise for Needham was where the edits happen: mostly on Wikimedia Commons and Wikidata, not Wikipedia itself. The final tab is a drill-down, the pattern every analytics dashboard ends up needing: pick a user, see which properties they touch and what kinds of changes they make.

## Why Streamlit carries the front end

The app is plain procedural Python: an auto-refresh call, a title, a sidebar of radio buttons mapped to functions, SQL queries with a GROUP BY, data frames, charts. "It's just that streamlit is making it super easy to render it to the screen," Mark Needham said at Conf42 Python 2022. He admits one non-Python ingredient: a bit of YAML to wire Pinot to Kafka.

## Who should watch

Application developers and data engineers who have a stream and want to see something on screen fast, and Python developers curious about Pinot as a serving layer. It is an introduction: no tuning, indexing strategy or scaling numbers, just the shortest path from events to an interactive dashboard.

## Related Conf42 talks

- Yoav Nordmann on [anomaly detection with Apache Pinot and ThirdEye](https://www.conf42.com/Cloud_Native_2023_Yoav_Nordmann_anomaly_detection_apache_pinot_thirdeye) at Conf42 Cloud Native 2023.
- Francesco Tisiot on [event-driven applications with Apache Kafka](https://www.conf42.com/Python_2021_Francesco_Tisiot_Apache_Kafka_event_driven_applications_streaming_platform_data_streamin) at Conf42 Python 2021.
- Steven Kolawole on [Streamlit data apps](https://www.conf42.com/Python_2021_Steven_Kolawole_Streamlit_DataApp_PyData_DevOps) at Conf42 Python 2021.

[Watch Mark Needham's talk](https://www.conf42.com/Python_2022_Mark_Needham_realtime_analytics_dashboard_streamlit_apache_pinot_apache_kafka)

[Watch the talk on YouTube](https://youtu.be/eXg9m2TM0dE).

## Watch the talk

[Building a real-time analytics dashboard with Streamlit, Apache Pinot, and Apache Kafka](https://www.conf42.com/Python_2022_Mark_Needham_realtime_analytics_dashboard_streamlit_apache_pinot_apache_kafka) at Conf42 Python 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

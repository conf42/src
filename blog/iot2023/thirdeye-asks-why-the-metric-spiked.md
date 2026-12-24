# An anomaly alert is half the job; ThirdEye goes after the why

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/iot2023/thirdeye-asks-why-the-metric-spiked

In short: Madhumita Mantri (StarTree) at Conf42 IoT 2023 on real-time anomaly detection and root-cause drill-downs with StarTree ThirdEye on Apache Pinot

A dashboard that shows a spike tells you something broke. It does not tell you which city, which device or which holiday did it. At Conf42 IoT 2023, Madhumita Mantri, Product Lead at StarTree, and Suvodeep Pyne, Founding Engineer at StarTree, walk through StarTree ThirdEye, an anomaly detection and root-cause tool built on Apache Pinot, and spend most of the half hour on the part after the alert fires.

It is a vendor talk with a live demo of the product. It is also an honest one about the boring work underneath: if your data model is wrong, your real-time alerts will be slow and expensive.

## Why is monitoring real-time metrics hard in the first place?

Madhumita frames the problem with an IoT example: devices spread over many locations start heating up, and you want to know before they shut down. Her list of obstacles is the familiar one for anyone who has run streaming pipelines: data volume and velocity, data quality and consistency, integrating sources that are partly online and partly offline, and latency that gets worse as the data grows.

Her opening line sums up the talk's stance. "Don't wait for a problem to become a crisis before you take action," Madhumita Mantri said at Conf42 IoT 2023.

Anomalies, in her framing, come in more than one shape: a sudden spike or dip, or a gradual change over time that nobody catches by eye. And the metric underneath can be stable, seasonal, trending upward or spiking at regular intervals, which is why one threshold rule does not fit all of them. Building that yourself means stitching storage, algorithms and an investigation UI together, and that stitching is the pitch for ThirdEye.

## What does the demo actually show?

Suvodeep runs a demo instance on a simulated rideshare dataset (think cab rides, with wait time as the metric). He creates an alert on summed wait time, flips the granularity from daily to hourly to show the seasonality, and picks the Matrix Profile algorithm, which he describes as a StarTree algorithm for patch-level analysis. With default settings it flags the one odd spike.

The more useful part is the multidimensional alert. Instead of watching total wait time, he slices it by ride type and city, and ThirdEye works out which slices carry the most weight. New York dominates; San Francisco economy rides are about 16% of the traffic. One alert then watches every one of those time series.

## How does it get from anomaly to cause?

Clicking an anomaly opens the root-cause analysis view. The top contributors point at traffic conditions, and the heat map backs it up: moderate traffic up 161% in the window, heavy traffic roughly tripled. ThirdEye also overlays events, in this case public holidays (Armed Forces Day turns up as a candidate), and the investigation can be saved and shared with the team, with a note on what the analyst concluded.

The second use case is sensor data: a temperature alert per device ID rather than on the overall sum, where the drill-down suggests more devices simply became active. That is the IoT angle in one screen: per-device alerts without writing one alert per device.

## The part most teams skip: modelling the data

The under-the-hood section is worth the watch even if you never touch ThirdEye. An anomaly detector queries constantly, every minute or five, so schema choices turn into compute bills. Suvodeep's example: "if you have your timestamp as a string, for example, these are typically much more expensive in terms of compute power to parse rather than if you have something like a long". Pre-computed time buckets avoid runtime transforms, and the StarTree index pre-computes metrics across dimensions so a query over a high-cardinality dataset is not a table scan.

He closes on plumbing: notifications by email and Slack, with PagerDuty listed as coming soon at the time, webhooks for your own integrations, an API-first design, a Helm chart for Kubernetes, and a community edition on GitHub that covers most of what the demo showed.

## Who should watch

Data and platform engineers who already have metrics in a real-time store and are tired of alerts that only say something is wrong. Skip it if you want algorithm internals; this is a product walkthrough plus solid data modelling advice.

## Related Conf42 talks

- Yoav Nordmann on [anomaly detection with Apache Pinot and ThirdEye](https://www.conf42.com/Cloud_Native_2023_Yoav_Nordmann_anomaly_detection_apache_pinot_thirdeye) at Conf42 Cloud Native 2023.
- Mark Needham on [a real-time analytics dashboard with Streamlit, Apache Pinot and Apache Kafka](https://www.conf42.com/Python_2022_Mark_Needham_realtime_analytics_dashboard_streamlit_apache_pinot_apache_kafka) at Conf42 Python 2022.
- Chloe Caron on [how well LLMs detect anomalies in your data](https://www.conf42.com/Large_Language_Models_LLMs_2024_Chloe_Caron_llms_detect_anomalies).

[Watch Madhumita Mantri and Suvodeep Pyne's talk](https://www.conf42.com/Internet_of_Things_IoT_2023_Madhumita_Mantri_Suvodeep_Pyne_business_metrics_startree_thirdeye)

[Watch the talk on YouTube](https://youtu.be/6OupH-3bEuA).

## Watch the talk

[Troubleshooting real-time business metrics with StarTree ThirdEye](https://www.conf42.com/Internet_of_Things_IoT_2023_Madhumita_Mantri_Suvodeep_Pyne_business_metrics_startree_thirdeye) at Conf42 Internet of Things (IoT) 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

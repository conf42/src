# Real-time IIoT analytics needs a real-time network first

Conf42 Blog, 2026-12-08. https://www.conf42.com/blog/iot2024/iiot-analytics-starts-with-the-network

In short: Akshat Kapoor (Alcatel-Lucent Enterprise) at Conf42 IoT 2024 on why best-effort networks can't carry real-time IIoT analytics, and what TSN, 5G and edge fix

Predictive maintenance gets the conference slides, but a vibration sensor's reading is useless if it arrives after the bearing has seized. At Conf42 Internet of Things (IoT) 2024, Akshat Kapoor, Director Product Management at Alcatel-Lucent Enterprise, walked through the three layers of an industrial IoT (IIoT) analytics system, sensing, communication and analytics, and argued that the middle one, the network, is where real-time ambitions usually fall over.

He knows the plumbing: at Alcatel-Lucent Enterprise he is responsible for the full range of Ethernet switching products, from campus LAN and industrial Ethernet to data centre switches. The talk is an architectural survey, no live demo, but a well-organised one.

## What does "real time" mean in a factory?

Kapoor defines real-time analytics by its deadline: the system has to analyse data and respond within a set window, which ranges from nanoseconds in network communications to milliseconds in medical diagnosis. Real-time IIoT analytics comes in two flavours, predictive and prescriptive, and that deadline is what separates them from descriptive dashboards.

The payoff is the familiar one. Instead of swapping a part as it nears its mean time to failure (MTTF), machine learning on live telemetry plus the part's history spots early warning signs before the failure age. Downtime is expensive, he notes, and costs climb fast once production deviates or stops.

## Sensors are the easy part, until you prepare the data

The sensing layer is vibration, temperature, pressure and current or power-consumption sensors, chosen for the machine and the parameter that best predicts its failures, and placed where they capture the most informative data. The pain is data preparation: sensors from different parts of a line produce wildly different data (some geotagged, some not), and Kapoor reminded the audience that data preparation takes up to 80% of the time and resources of a data analysis operation.

## Why can't the plant network just be IP?

This is the heart of the talk. "The current package switch network, which is based on best effort, is not sufficient to meet the requirements of real time analytics in IIoT," Akshat Kapoor said at Conf42 IoT 2024 (packet-switched, the transcript mishears it).

Different workloads want different things. Robots and drones need predictability. Safety systems and electrical utilities need low latency. Sensor aggregation needs bandwidth. Wearables need wireless. Everyone needs security and, crucially, a shared sense of time. His toolbox, with no one-size-fits-all:

- **SDN** to manage heterogeneous networks and prioritise real-time tasks.
- **Time-Sensitive Networking (TSN)**, the IEEE Ethernet standards for bounded latency, low jitter and minimal packet loss at the data link layer, increasingly paired with OPC UA for interoperability.
- **Real-time-aware wireless**, carrying TSN methods over to Wi-Fi.
- **Private 5G with network slicing**, logically separate virtual networks on one physical network.
- **Device-layer tricks** such as priority-aware packet processing and MAC-layer filtering, so best-effort traffic doesn't starve real-time tasks.

## Cloud, edge, or a digital twin?

For the analytics layer he compares three architectures. Pure cloud gives you compute but brings latency, bandwidth limits and flaky connections. Edge-cloud collaboration processes near the devices and sends heavy analytics and storage to the cloud. The newcomer is the digital twin, a virtual replica continuously updated with real-time data, paired with discrete-event or hybrid simulation; in the hybrid case the twin runs as another node of the physical system and provides adaptive control.

## Which models actually get used?

A compact cheat sheet: SVMs and decision trees for supervised failure classification; k-means and PCA when you have little labelled failure data and want anomaly detection; CNNs for vibration and acoustic signatures; LSTMs trained on sensor history plus failure timestamps to predict remaining useful life (RUL); and CNN-LSTM hybrids that combine feature extraction with time-series modelling.

He closes with the unsolved bits: volume, velocity and variety of data, the lack of standardisation between wired and wireless networks for things like TSN and quality of service, and security, with GDPR and ISO 27001 as the compliance anchors.

## Who should watch

Data and ML engineers moving into industrial settings who have never had to think about the network, and OT engineers who want a map of where analytics architectures are heading. If you already run TSN in production, the networking section is a refresher.

## Related Conf42 talks

- Muruga Angamuthu on [industrial IoT maintenance](https://www.conf42.com/Platform_Engineering_2025_Muruga_Angamuthu_industrial_iot_maintenance) at Conf42 Platform Engineering 2025.
- Vinoth Manamala on [digital twins in manufacturing](https://www.conf42.com/Cloud_Native_2025_Vinoth_Manamala_digital_twins_manufacturing) at Conf42 Cloud Native 2025.
- Tadeh Hakopian on [information visualisation and digital twins](https://www.conf42.com/Internet_of_Things_IoT_2023_Tadeh_Hakopian_information_visualization_digital_twins) at Conf42 IoT 2023.

[Watch Akshat Kapoor's talk](https://www.conf42.com/Internet_of_Things_IoT_2024_Akshat_Kapoor_analytics_iiot)

[Watch the talk on YouTube](https://youtu.be/7i6-UH696k0).

## Watch the talk

[Real-Time Analytics in IIoT: Transforming Data Into Decisions](https://www.conf42.com/Internet_of_Things_IoT_2024_Akshat_Kapoor_analytics_iiot) at Conf42 Internet of Things (IoT) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

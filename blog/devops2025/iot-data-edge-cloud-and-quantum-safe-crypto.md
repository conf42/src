# IoT data belongs at the edge first, and its crypto needs a quantum plan

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/devops2025/iot-data-edge-cloud-and-quantum-safe-crypto

In short: Gokul Balaguruswamy Naidu of Amazon at Conf42 DevOps 2025 maps IoT data from sensor to cloud and argues lightweight post-quantum crypto is next.

An IoT fleet is a distributed system where most of the nodes run on a battery and speak a different protocol. At Conf42 DevOps 2025, Gokul Balaguruswamy Naidu, Software Development Manager at Amazon, walked through how IoT data is collected, moved, stored and processed across edge and cloud, and ended on the problem most IoT architectures haven't started on: cryptography that survives quantum computers on devices with almost no compute to spare.

It's a structured survey rather than a case study, closer to a well-organised lecture than a war story, and a good one to hand to someone joining an IoT team.

## Four layers, one data path

Gokul uses the standard layered model. The perception layer is sensors, RFID readers and smart devices capturing temperature, motion and environmental readings. The network layer moves that data with lightweight protocols such as MQTT and CoAP, designed for constrained devices. The processing layer mixes edge and cloud to analyse it in time to matter, and the application layer turns it into dashboards and decisions. His smart city example: traffic sensors feeding central dashboards that steer traffic management in real time.

## Process close, archive far

The core architectural point is that centralised designs don't fit IoT. Combining edge and cloud cuts bandwidth and latency, which matters in industrial automation. Fog computing adds an intermediate tier where local gateways preprocess data before it goes to the cloud, useful in manufacturing where milliseconds count. Microservices let teams update one function without redeploying the whole system; his example is smart agriculture, where edge microservices watch soil conditions and pull weather predictions from the cloud.

Storage follows the same split. Cloud storage brings petabyte scale with geographic replication and tiering. Edge storage brings the very low latency autonomous vehicles need. Hybrid setups decide placement, sometimes with ML optimising for cost and access time, so a smart home keeps fresh security camera footage locally and ships history to the cloud. Processing is both batch, for historical trends, and streaming, using in-memory systems for continuous flows, with ML on top for predictive maintenance and anomaly detection.

## The usual suspects, honestly listed

Gokul doesn't pretend it's easy. Integration is hard because of diverse protocols, platforms and legacy systems. Latency is hard because network conditions in distributed deployments fluctuate a lot. Devices are short on CPU, memory and battery. The emerging fixes he points to are 5G for latency, containers and microservices for integration and scaling, energy harvesting and better batteries for longevity, and edge intelligence, such as drones analysing data locally to navigate terrain.

## Quantum-safe crypto is the pivotal research area

The closing section is the most forward-looking. RSA and ECC rest on factorisation and discrete logarithm problems that quantum computers can solve efficiently. Post-quantum cryptography uses problems believed hard for both classical and quantum attackers: lattice-based schemes (finding short vectors in lattices), hash-based schemes and code-based cryptography.

The IoT twist is that these algorithms need to be lightweight and energy efficient enough for constrained devices without hurting performance or battery life. Gokul argues research should focus on efficient implementations for IoT and on protocols to migrate existing fleets to quantum-safe infrastructure. Devices deployed in the field today may still be running long after the cryptography protecting them stops being safe, which is the real reason to start early.

## Who should watch

Engineers new to IoT who want the whole data path in one sitting, architects deciding what to process at the edge versus the cloud, and security folks who haven't yet considered what post-quantum migration means for a fleet of constrained devices. If you already run a production IoT pipeline, the quantum section is the part to jump to.

## Related Conf42 talks

- [Anais Dotis-Georgiou on an IoT monitoring app with edge-to-cloud replication](https://www.conf42.com/Python_2023_Anais_DotisGeorgiou_iot_monitoring_app_influxdb_flask_edge_cloud_replication), the hands-on version of the hybrid idea.
- [Bhanudeepti Chinta on IoT data lakehouse architectures](https://www.conf42.com/Internet_of_Things_IoT_2025_Bhanudeepti_Chinta_lakehouse_analytics_scalable).
- [Gayathri Jeganmohan on quantum-powered IoT and security](https://www.conf42.com/Quantum_Computing_2025_Gayathri_Jeganmohan_quantum_iot_security).

[Watch Gokul Balaguruswamy Naidu's talk](https://www.conf42.com/DevOps_2025_Gokul_Balaguruswamy_Naidu_iot_data_security)

[Watch the talk on YouTube](https://youtu.be/4AqvSsPRKAA).

## Watch the talk

[Transforming IoT Data Management: Scalable Architectures and Security Innovations](https://www.conf42.com/DevOps_2025_Gokul_Balaguruswamy_Naidu_iot_data_security) at Conf42 DevOps 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

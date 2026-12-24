# Let the edge decide, let the cloud think - IoT and AI across multi-cloud

Conf42 Blog, 2026-12-08. https://www.conf42.com/blog/iot2024/iot-ai-multicloud-edge-decides

In short: Nandakumar Ramachandran Pezhery (Xoriant) at Conf42 IoT 2024 on IoT plus AI for real-time multi-cloud optimisation, edge-first, with Kubernetes in the middle

Every hyperscaler sells a tool to manage your multi-cloud estate, and each one works best inside its own cloud. At Conf42 Internet of Things (IoT) 2024, Nandakumar Ramachandran Pezhery, Vice President - Cloud Solutions at Xoriant, argued that AI fed with IoT data is what fills the gap: local, latency-sensitive decisions at the edge, heavy analytics in whichever cloud suits, and Kubernetes keeping the workloads portable between them.

The abstract promised 15 minutes and the talk comes in under ten: a quick, vendor-heavy tour of the services involved, one customer result, and a pitch for agentic AI at the edge. No code or architecture deep-cuts, but a useful map of which managed service does what.

## Why isn't each cloud's own tool enough?

Organisations go multi-cloud for flexibility, to avoid lock-in and to put each application where it runs best, across AWS, Azure and GCP. The cost is managing workloads, security and spend across all of them. The hyperscalers do offer answers, AWS Control Tower, Azure Arc and Google Anthos, but each is designed around its own ecosystem. Hybrid options such as AWS Outposts and Azure Stack bring cloud on premises, but for edge use cases he sees them as bolt-ons rather than purpose-built. That gap, in his framing, is the opening for AI.

## Who does what between edge and cloud?

His split is the useful part of the talk. IoT devices produce a continuous stream; protocols such as MQTT and CoAP carry it with low latency. Edge platforms like AWS IoT Greengrass and Azure IoT Edge preprocess and run local inference on latency-sensitive data (the slides call this data gravity), while the cloud does long-term analytics and model training with SageMaker, Azure Machine Learning or Vertex AI. AWS IoT Core handles edge-to-cloud transfer and Azure IoT Hub device management.

Kubernetes, with a service mesh such as Istio, is the glue. Because containerised applications don't carry a whole operating system, they can be moved between providers based on cost and performance, and data can go to the nearest server for processing. AI-driven orchestration then scales pods up or down from runbook automation triggered by alerts: data volume at the edge, processing demand at the centre, or plain cost.

## What does agentic AI add?

His definition is pragmatic: AI that makes decisions autonomously from real-time IoT data, at the edge or in the cloud as needed. Greengrass running SageMaker-trained models lets devices act locally while syncing with the cloud for broader insights. "That's how it is supposed to be designed," Nandakumar Ramachandran Pezhery said at Conf42 IoT 2024.

Use cases on his list: predictive maintenance across a multi-cloud estate, real-time supply chain rerouting over MQTT, building management (HVAC, lighting, energy), personalised customer experiences and coordinating autonomous vehicles. Smart cities combine LoRaWAN sensors with Azure Digital Twins for traffic and infrastructure; OPC UA shows up for industrial IoT and DDS for deterministic communication in smart grids.

## Does it pay off?

His one hard number comes from a large manufacturing customer he worked with: vibration sensors over MQTT, failure patterns detected by agentic AI, and proactive alerts. The result was about 84% less downtime, nearly 12% cost savings and 8% additional production. At the scale of a big production line, as he points out, that is a lot. Other examples, such as sharing patient data across clouds or AI route optimisation with live traffic data, are described without figures.

## Who should watch

Architects deciding where IoT workloads should run across clouds and the edge, who want a quick inventory of the managed services and protocols in play. If you already run Greengrass or IoT Edge in production, expect a summary rather than new tricks.

## Related Conf42 talks

- Arun Pandiyan Perumal on [monitoring multi-cloud with observability](https://www.conf42.com/Cloud_Native_2025_Arun_Pandiyan_Perumal_monitoring_multicloud_observability) at Conf42 Cloud Native 2025.
- Madhu Niranjan Reddy Puduru on [vision processing at the edge](https://www.conf42.com/Internet_of_Things_IoT_2025_Madhu_Niranjan_Reddy_Puduru_vision_edge_processing) at Conf42 IoT 2025.
- Tim Spann and David Kjerrumgaard on [edge AI with Flink, NiFi and Pulsar](https://www.conf42.com/Internet_of_Things_IoT_2023_Tim_Spann_David_Kjerrumgaard_flipn_stack_edge_ai_flink_nifi_pulsar) at Conf42 IoT 2023.

[Watch Nandakumar Ramachandran Pezhery's talk](https://www.conf42.com/Internet_of_Things_IoT_2024_Nandakumar_Ramachandran_Pezhery_ai_multicloud)

[Watch the talk on YouTube](https://youtu.be/OjhJ7Ox_W_s).

## Watch the talk

[IoT and AI-Powered Real-Time Optimization Across Multi-Cloud](https://www.conf42.com/Internet_of_Things_IoT_2024_Nandakumar_Ramachandran_Pezhery_ai_multicloud) at Conf42 Internet of Things (IoT) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

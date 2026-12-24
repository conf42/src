# Why industrial IoT outgrows the monolith, and where Kubernetes fits

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/cloud2025/kubernetes-for-industrial-iot-ecosystems

In short: Gayathri Jeganmohan of Microsoft at Conf42 Cloud Native 2025 on moving industrial IoT from monoliths to Kubernetes, with Azure IoT Operations as the case study.

A factory can't wait for a monolith to restart. At Conf42 Cloud Native 2025, [Gayathri Jeganmohan](https://www.conf42.com/Cloud_Native_2025_Gayathri_Jeganmohan_kubernetes_uptime_reliability), Software Engineer at Microsoft, argued that industrial IoT systems have outgrown tightly coupled architectures, compared the three ways to run microservices, and walked through Azure IoT Operations as a Kubernetes-native example running in industry.

It's an architecture overview, not a hands-on session: good for orienting yourself, light on YAML.

## The monolith fails all at once

Jeganmohan describes the classic industrial stack as four layers deployed as one unit: a device layer close to the sensors, a data ingestion layer, business logic and a UI. Tightly coupled, so when the business logic breaks, everything waits for it. Adding a new capability, her example being an app that calls an AI model, means testing the whole thing and taking it down to ship. That works for a small operation. With many devices and many factories, and with latency that matters when a machine is overheating, she argues it simply fails.

## Kubernetes, serverless or plain VMs

Before picking Kubernetes she lays out the alternatives honestly. Serverless functions such as Azure Functions or AWS Lambda are event-driven and fully managed, a good fit for work that only runs when something changes. Traditional VMs give direct control of hardware and suit legacy constraints or security rules that keep software off the cloud. Kubernetes, which she compares to a conductor deciding whether the guitarist or the pianist goes first, is the choice when you need orchestration, autoscaling, self-healing and observability at scale.

## Five reasons it suits the plant floor

Her case for Kubernetes rests on five points:

- **Scalability and resilience**: horizontal and vertical pod scaling, self-healing restarts, and multi-node failover so another node picks up when one dies.
- **Edge, on-prem and cloud**: lightweight distributions like K3s and MicroK8s run on low-power industrial gateways, and multi-cloud means you don't have to go all in on one provider.
- **Security**: role-based access control for fine-grained permissions, plus network policies and audit logging.
- **Observability**: Prometheus and Grafana for metrics and alerting, so a hot machine gets attention in real time.
- **Delivery**: CI/CD, quick rollbacks to the previous version, and blue-green deployments to test before production.

The abstract puts numbers on the move: 40% faster deployments, 99.9% uptime, 30% cost reduction and 3x better fault isolation. In the talk these are presented as the benefits of the approach rather than measurements from one named system, so read them as targets, not a benchmark. The mechanisms behind them (rolling updates, workload rescheduling across nodes, scaling down when idle, namespace and pod isolation) are the useful part.

## The case study: Azure IoT Operations

The last section maps the ideas onto Microsoft's Azure IoT Operations. On the left of the diagram sits the factory: IP cameras and OPC UA devices. Those workloads run on Kubernetes, with an edge-native, highly available MQTT broker that makes the system event-driven as well as containerised, and data flows that convert formats before the data reaches the cloud. Azure Arc lets you manage the edge from the cloud, GitOps handles deployments and rolling updates, and the data lands in services like Event Hubs, Event Grid, Fabric, Data Explorer and Power BI. Since she works at Microsoft, treat it as the home-team example; the pattern of Kubernetes plus an MQTT broker at the edge travels to other stacks.

## Who should watch

Engineers and architects in manufacturing or IIoT who are still running a monolith and need the vocabulary to argue for a change. Kubernetes veterans won't learn new mechanics here; they may find the edge-gateway framing useful when explaining the move to plant engineers.

## Related Conf42 talks

- [Building Scalable AI/ML Platforms for Industrial IoT](https://www.conf42.com/Platform_Engineering_2025_Muruga_Angamuthu_industrial_iot_maintenance) by Muruga Angamuthu at Conf42 Platform Engineering 2025.
- [Real-Time Analytics in IIoT: Transforming Data Into Decisions](https://www.conf42.com/Internet_of_Things_IoT_2024_Akshat_Kapoor_analytics_iiot) by Akshat Kapoor at Conf42 IoT 2024.
- [Building the Largest Raspberry Pi Kubernetes PostgreSQL Cluster](https://www.conf42.com/Internet_of_Things_IoT_2024_Guillermo_Ruiz_raspberrypi_kubernetes_postgresql) by Guillermo Ruiz at Conf42 IoT 2024, Kubernetes on very small hardware.

[Watch Gayathri Jeganmohan's talk](https://www.conf42.com/Cloud_Native_2025_Gayathri_Jeganmohan_kubernetes_uptime_reliability) or the [YouTube recording](https://youtu.be/3a7ztQ4timU).

## Watch the talk

[10x Scalability & 99.99% Uptime: Kubernetes for Industrial Ecosystems](https://www.conf42.com/Cloud_Native_2025_Gayathri_Jeganmohan_kubernetes_uptime_reliability) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

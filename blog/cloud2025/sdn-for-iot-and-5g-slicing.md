# IoT and 5G need networks you program, not networks you rewire

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/cloud2025/sdn-for-iot-and-5g-slicing

In short: Sai Charan Madugula at Conf42 Cloud Native 2025 on software-defined networking for IoT and 5G, from network slicing and OpenFlow to edge computing.

Hardware-centric networks were designed for a world where you could schedule a change window. Sai Charan Madugula argued at Conf42 Cloud Native 2025 that IoT and 5G have ended that world, and that software-defined networking, which separates the control plane from the data plane, is what lets networks keep up with billions of devices and sub-millisecond latency targets.

It is a short conceptual overview, around 15 minutes, built on use cases and industry figures rather than a lab demo. Good as a refresher on why SDN matters for cloud-native systems at the edge.

## The rigid network problem

Sai Charan's opening statistic is that over 127 new devices connect to the internet every second, and he cites a forecast of more than 75 billion connected devices by 2025. 5G raises the bar further with latency under one millisecond, which is what autonomous driving and remote surgery need, and speeds above 20 Gbps for streaming and AR/VR.

Traditional networks, configured box by box in hardware, cannot reallocate themselves fast enough for that. SDN's move is to pull the decisions out of the switches into a centralised, programmable control plane. That gives three things he keeps returning to: centralised control with real-time programmability, dynamic allocation of bandwidth and compute where demand is, and flexibility because configuration is software rather than hardware.

## Slicing one network into many

The most useful section for cloud engineers is 5G network slicing, which SDN makes possible: several virtual networks on the same physical infrastructure, each tuned for its traffic. Sai Charan describes two slices:

- **Enhanced Mobile Broadband (eMBB)**: high throughput for HD streaming, VR and gaming.
- **Ultra-Reliable Low-Latency Communication (URLLC)**: for autonomous vehicles, remote surgery and industrial automation.

His metaphor is virtual lanes, each with its own quality of service. If you have ever argued for separate node pools in Kubernetes, the idea will feel familiar.

He walks through smart cities (smart grids, faster fault detection, adaptive traffic management) and industrial IoT (fine-grained monitoring, predictive maintenance, automated control across thousands of sensors and actuators) as the places SDN pays off. The percentages he quotes for those are industry claims, not results from a named deployment.

## Centralised control has a latency cost

The talk is candid about SDN's weak spots: integrating with legacy systems and mixed protocols, latency from a centralised controller in time-sensitive applications, and keeping performance as distributed networks grow.

His fix for latency is edge computing. Processing data close to where it is generated cuts round trips and supports real-time decisions for IoT and 5G workloads. OpenFlow appears as the standard that makes this workable across vendors: one protocol between controller and switches, so you can mix equipment and push policy changes centrally. Dynamic spectrum allocation rounds it out, squeezing more devices onto the same airwaves.

## Who should watch

Cloud and platform engineers whose workloads are moving to the edge or onto telco infrastructure and who want the networking vocabulary: control plane, slicing, OpenFlow. Network engineers who already run SDN will find it introductory.

## Related Conf42 talks

- [Andrey Slastenov on the role of IoT and 5G devices in DDoS attacks](https://www.conf42.com/DevSecOps_2023_Andrey_Slastenov_iot_5g_devices_ddos_threat_landscape) is the security flip side of all those devices.
- [Ravi Theja Kambhampati on routing and switching foundations for network resilience](https://www.conf42.com/Incident_Management_2024_Ravi_Theja_Kambhampati_38_network_resilience_scalability) covers what sits underneath SDN.
- [Maksim Kupriianov on network incidents](https://www.conf42.com/Incident_Management_2024_Maksim_Kupriianov_solving_network_incidents) is for when the programmable network still breaks.

[Watch Sai Charan's talk](https://www.conf42.com/Cloud_Native_2025_Sai_Charan_Madugula_networking_iot_5g)

[Watch the talk on YouTube](https://youtu.be/DCeyk4ympwM).

## Watch the talk

[Empowering Cloud-Native Solutions with Software-Defined Networking for IoT and 5G](https://www.conf42.com/Cloud_Native_2025_Sai_Charan_Madugula_networking_iot_5g) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

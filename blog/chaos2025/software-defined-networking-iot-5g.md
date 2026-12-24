# Software-defined networking as the control plane for IoT and 5G

Conf42 Blog, 2026-12-05. https://www.conf42.com/blog/chaos2025/software-defined-networking-iot-5g

In short: Sai Charan Madugula of the University of Central Missouri at Conf42 Chaos Engineering 2025 on SDN, 5G network slicing, smart grids and deployment hurdles.

Configuring every switch, router and firewall by hand was tolerable when a network had dozens of boxes. With billions of IoT sensors and 5G slices, it isn't. At Conf42 Chaos Engineering 2025, Sai Charan Madugula of the University of Central Missouri gave an overview of software-defined networking (SDN) and why separating the control plane from the data plane is what makes IoT and 5G networks manageable.

This is an introduction, suited to software engineers who meet networking from the application side. It explains the concepts and the use cases rather than walking through a controller configuration.

## Split the brain from the muscle

The key idea is old in software and still new to many networks. In traditional networking each device decides and forwards on its own, configured one at a time, which is slow and error-prone. SDN separates the control plane, which decides where traffic should go, from the data plane, which forwards packets according to those decisions. Centralised software controllers then manage, optimise and automate the whole network.

Madugula's list of benefits follows from that: central control that cuts manual configuration and human error, programmability so the network adjusts to real-time conditions, automation, and lower cost. Changes that take weeks on a traditional network become policy updates.

## Slices for different jobs

The 5G section is the most concrete. SDN enables network slicing, where an operator carves virtual networks with different guarantees out of one physical network. His three examples: a slice for autonomous vehicles tuned for ultra-reliable low-latency communication (URLLC), a slice for enhanced mobile broadband serving 4K video and cloud gaming, and a slice for massive IoT such as smart meters and environmental sensors.

SDN also assigns spectrum and bandwidth to match real-time demand, from low-power sensors to AR/VR, and optimises paths to cut latency for remote surgery, smart factories and synchronised robotics. For IoT in general it prioritises critical flows and rebalances bandwidth so millions of devices can share a network.

## Where it shows up

He walks through smart cities (traffic management, air-quality sensing, emergency response), industrial IoT (predictive maintenance, monitoring 10,000-plus sensors on a factory floor), vehicle-to-everything communication, and smart grids, where telemetry, load balancing and anomaly detection isolate faults quickly. The talk attaches percentages to several of these (up to 30 percent less traffic congestion, for one) without naming the deployments behind them.

## The hard parts

The talk is honest that SDN has its own problems. Integrating with legacy hardware networks needs compatibility strategies. Controllers become a latency bottleneck if they can't process data in real time. And large deployments need distributed controllers and a hierarchical architecture to scale.

The proposed answers are edge computing to move processing closer to devices, open protocols such as OpenFlow for interoperability, and software-defined security that builds threat awareness into the network itself. Looking ahead, he expects AI-driven, self-healing networks that predict failures before users notice.

## Who should watch

Developers and SREs who work on IoT platforms, telecom-adjacent systems or edge deployments and want a primer on what SDN and slicing mean for their traffic. Network engineers who already run SDN will find it a high-level recap.

## Related Conf42 talks

- [Zero Trust Security with IoT](https://www.conf42.com/Web_30_2022_Syed_Rehan_zero_trust_security_iot) by Syed Rehan at Conf42 Web3 2022.
- [Unveiling the Vital Link between IoT and Mobile: The Power of Telemetry](https://www.conf42.com/Internet_of_Things_IoT_2024_Matteo_Crippa_mobile_telemetry) by Matteo Crippa at Conf42 IoT 2024.
- [Cloud Network Segmentation in pursuit of Zero Trust](https://www.conf42.com/Platform_Engineering_2023_Atif_Siddiqui_cloud_network_segmentation_in_pursuit_of_zero_trust) by Atif Siddiqui at Conf42 Platform Engineering 2023.

[Watch Sai Charan Madugula's talk](https://www.conf42.com/Chaos_Engineering_2025_Sai_Charan_Madugula_iot_networking_agility)

[Watch the talk on YouTube](https://youtu.be/2TH9LebnNOA).

## Watch the talk

[Empowering IoT and 5G with Software-Defined Networking: A Blueprint for Agility, Scalability, and Intelligence](https://www.conf42.com/Chaos_Engineering_2025_Sai_Charan_Madugula_iot_networking_agility) at Conf42 Chaos Engineering 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

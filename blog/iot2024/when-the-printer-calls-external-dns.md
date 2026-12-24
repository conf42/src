# When the printer starts calling an external DNS server

Conf42 Blog, 2026-12-07. https://www.conf42.com/blog/iot2024/when-the-printer-calls-external-dns

In short: Amod Darshane (CDW) at Conf42 Internet of Things (IoT) 2024 on combining network segmentation with zero trust to contain IoT threats

A printer should talk to its print server and the monitoring system, and nothing else. When it starts querying an external DNS server, that's your red flag. Amod Darshane, Senior Consulting Engineer at CDW, used that example at Conf42 Internet of Things (IoT) 2024 to make his case: network segmentation contains IoT devices, zero trust keeps checking who they are, and you need both.

Darshane has about 16 years in networking, from route-and-switch work through network access control to SD-WAN and SASE projects, and the talk reads like it: a practitioner's tour of the building blocks, with the vocabulary explained along the way.

## Why are IoT devices such easy targets?

His list is familiar to anyone who has put sensors on a corporate network. Many IoT devices lack robust security protocols. Limited processing power and storage rule out heavyweight security agents. There are a lot of them, and they are prone to malware, DDoS and data breaches.

The wider threats compound it. Advanced persistent threats can sit undetected for around nine to twelve months while they quietly collect data. Insider threats come from employees, contractors and third-party vendors with legitimate access. And workloads are spread across data centres, cloud and multi-cloud, so the area to monitor keeps growing. Attackers, he notes, use AI to become more productive too.

## Segmentation, from VLANs to air gaps

Network segmentation splits the network into smaller isolated parts so a breach in one doesn't spread. Darshane covers the range: VLANs as logical broadcast domains (guest separate from corporate, printers with their own access), VRFs to separate guest, corporate and IoT traffic, fully air-gapped physical networks for IoT, and DMZs for applications exposed to the internet, with only the necessary ports open.

Next-generation firewalls get their own section: application-aware rules, deep packet inspection, intrusion prevention, geolocation filtering, multi-tenancy, and VRF and SD-WAN features on the same box. Software-defined networking adds zero-touch provisioning, where a device gets a DHCP address, calls home for its certificates and configuration, and configures itself.

## Zero trust, where identity expires

Zero trust is never trust, always verify. A device or user identity doesn't stay valid indefinitely; it is re-authenticated over time, and authorisation follows authentication with least-privilege access. The components he lists are identity and access management with MFA, micro-segmentation at the application or workload level, continuous monitoring with anomaly detection, SSO integrated with Active Directory, and role- or attribute-based access control.

His favourite example comes from network access control. A device authenticates with a certificate issued by the enterprise root CA and is placed in the right VLAN dynamically. When that certificate expires, it doesn't lose the network; it drops into a restricted VLAN where it can only fix its certificate.

## Why one without the other falls short

The synergy section is the argument of the talk. "the segmentation alone doesn't solve the problem of identity verification," Amod Darshane said at Conf42 Internet of Things (IoT) 2024. Segmentation limits where an attacker can go; zero trust verifies every device and user even inside a trusted segment, with policies that change as a device's compliance changes. Together they stop lateral movement, east-west as well as north-south, and make anomalies like the chatty printer visible.

He sketches two deployments: smart manufacturing plants, where IoT sensors go into their own VLANs under zero-trust access policies so malware can't spread through them, and healthcare facilities, where medical IoT devices are segmented and authenticated to prevent unauthorised access.

## Where do you start?

His practical advice is unglamorous: identify your critical assets and group them logically, keep a single source of truth for inventory, audit it annually, then run a network assessment, apply zero-trust principles to critical applications first, and keep monitoring with behavioural analytics.

## Who should watch

Network and security engineers bringing IoT devices onto enterprise networks, and developers who want the networking vocabulary (VLAN, VRF, NAC, DMZ, ZTP) explained in one sitting. It is an overview, not a configuration walkthrough.

## Related Conf42 talks

- Atif Siddiqui on [cloud network segmentation in pursuit of zero trust](https://www.conf42.com/Platform_Engineering_2023_Atif_Siddiqui_cloud_network_segmentation_in_pursuit_of_zero_trust) at Conf42 Platform Engineering 2023.
- Syed Rehan on [zero trust security with IoT](https://www.conf42.com/Web_30_2022_Syed_Rehan_zero_trust_security_iot) at Conf42 Web 3.0 2022.
- Chakradhar Sunkesula on [a multi-layered AI-driven security framework](https://www.conf42.com/Internet_of_Things_IoT_2024_Chakradhar_Sunkesula_security_ai), also at Conf42 Internet of Things (IoT) 2024.

[Watch Amod Darshane's talk](https://www.conf42.com/Internet_of_Things_IoT_2024_Amod_Darshane_cybersecurity_network)

[Watch the talk on YouTube](https://youtu.be/LARlizhpKyI).

## Watch the talk

[Enhancing IoT Cybersecurity: Leveraging Network Segmentation and Zero Trust Architecture for Robust Threat Protection](https://www.conf42.com/Internet_of_Things_IoT_2024_Amod_Darshane_cybersecurity_network) at Conf42 Internet of Things (IoT) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

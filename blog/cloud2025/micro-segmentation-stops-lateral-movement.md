# Micro-segmentation means a hacked web server can't reach the database

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/cloud2025/micro-segmentation-stops-lateral-movement

In short: Venkata Nedunoori of dentsu international at Conf42 Cloud Native 2025 on micro-segmentation in the cloud and a phased rollout that won't break your apps.

Guarding the front door is not much use if every room inside is unlocked. That is the analogy Venkata Nedunoori, Associate Director of Software Engineering at dentsu international, built his Conf42 Cloud Native 2025 talk on: micro-segmentation splits a cloud network into small isolated segments with their own policies, so an attacker who gets in through one workload cannot move laterally to the rest.

The talk is pitched at both technical and non-technical listeners, and it is at its best in the second half, where Venkata explains how to roll segmentation out without taking production down.

## Flat networks are a gift to attackers

Traditional security trusted everything inside the perimeter. In a flat network, one exploited system gives an attacker unrestricted reach, and lateral movement is exactly how advanced persistent threats, ransomware and insider attacks spread. In the cloud the perimeter barely exists anyway, since workloads span data centres and providers and scale up and down by the minute.

Venkata's worked example is a three-tier e-commerce app. Without segmentation, a compromised web server can talk to the application tier and then to the database full of customer data. With it, the web tier may call the app tier and nothing else, and the database is out of reach even for an attacker who is already inside.

## Policies follow identity, not IP addresses

The key difference from classic VLAN and subnet segmentation is granularity and context. Policies attach to individual workloads, containers or even processes, and decisions use application type, user identity, workload tags and security posture instead of IP addresses alone. That is what lets policy follow a workload when it moves or scales, which static firewall rules cannot do.

He names the enforcement options: host-based firewalls, hypervisor controls, software-defined networking, and in cloud-native setups AWS security groups, Azure network security groups and Kubernetes network policies. On the commercial side he mentions VMware NSX and Cisco Tetration.

Three components hold it together: policy enforcement, visibility (flow monitoring, packet inspection, analytics, so you know the real traffic before you block any of it) and automation, because nobody can hand-maintain thousands of rules in an environment that changes hourly.

## Monitor first, enforce later

This is the advice worth the watch. Do not segment everything at once; that, in his words, can lead to a disaster. Instead:

1. Map application dependencies and network flows.
2. Define policies from the observed traffic patterns.
3. Deploy segmentation in monitoring mode and let it soak.
4. Enforce gradually, starting with non-critical workloads.

He also lists the pitfalls he has seen: over-segmentation that breaks applications, static rules that rot, performance overhead from inspection, operational load, and developers pushing back when policies slow them down. The fixes are dynamic policies, orchestration, regular audits and involving cross-functional teams in testing. Finance and healthcare, with PCI DSS, HIPAA and GDPR obligations, are his main use cases.

## Who should watch

Platform and security engineers about to introduce network policies on a cluster that never had them, and anyone who needs to explain lateral movement to a non-security stakeholder. Seasoned zero trust practitioners will know the concepts; the phased rollout checklist is still a good sanity check.

## Related Conf42 talks

- [Atif Siddiqui on cloud network segmentation in pursuit of zero trust](https://www.conf42.com/Platform_Engineering_2023_Atif_Siddiqui_cloud_network_segmentation_in_pursuit_of_zero_trust) is the closest companion.
- [Md Azmal on Istio ambient mesh for zero trust](https://www.conf42.com/Kube_Native_2023_Md_Azmal_ambient_mesh_sidecar_zero_trust) shows a service-mesh route to the same goal.
- [Vijayakumar Venganti on automating trust verification across 5G DevOps pipelines](https://www.conf42.com/DevOps_2026_Vijayakumar_Venganti_zerotrust_security_networks) carries zero trust into delivery pipelines.

[Watch Venkata's talk](https://www.conf42.com/Cloud_Native_2025_Venkata_Nedunoori_security_segmentation_optimization)

[Watch the talk on YouTube](https://youtu.be/3v0pNOqp3Bg).

## Watch the talk

[Innovative Approaches to Security: Micro-Segmentation's Impact on Cloud Environments](https://www.conf42.com/Cloud_Native_2025_Venkata_Nedunoori_security_segmentation_optimization) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

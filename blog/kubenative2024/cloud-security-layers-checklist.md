# Five layers of cloud defence, and the misconfigured firewall that beat them

Conf42 Blog, 2026-12-11. https://www.conf42.com/blog/kubenative2024/cloud-security-layers-checklist

In short: Venukumar Chirlawar (Amazon) at Conf42 Kube Native 2024 on layered cloud security - network, app, encryption, IAM, endpoints - plus threat detection

Defence in depth only works if every layer is actually configured, and the most famous cloud breach in the talk came down to one that was not. At Conf42 Kube Native 2024, Venukumar Chirlawar, Senior Software Development Engineer at Amazon, lays out a multi-layered model for securing cloud environments (network, application, data encryption, identity and access management, endpoints), then adds advanced threat detection and proactive measures on top.

It is a structured overview rather than a hands-on session: no demo, no Kubernetes manifests, and no product walkthrough. Think of it as a checklist with explanations, good for building a mental model or sanity-checking a security programme. The abstract also mentions WAFs, SIEM and a 79% cut in breach response time; those do not feature in the recording, which sticks to the five layers.

## Why layers, and not a better wall?

Chirlawar frames the stakes with the cloud market heading for $1.3 trillion by 2025 and a familiar list of threats: data breaches from poor access controls or vulnerable applications, insecure APIs, insider threats that bypass perimeter defences, and the compliance load of GDPR and HIPAA. The layered approach answers all of them with redundancy. "This holistic strategy ensures that if one layer of security is compromised, others remain intact to protect the system," Venukumar Chirlawar said at Conf42 Kube Native 2024.

He walks data through the stack in order: the network layer filters traffic, the application layer relies on secure code and vulnerability management, encryption protects data at rest and in transit, IAM decides who gets in under what conditions, and endpoint protection covers the laptops and phones that are a common attack vector.

## What goes in each layer?

**Network.** Firewalls with predefined rules to protect virtual networks, next-generation firewalls adding deep packet inspection and application awareness, IDS to spot deviations and raise alerts, IPS to drop or reroute malicious traffic, DDoS protection that is usually built into the cloud provider's infrastructure, and VPNs for encrypted tunnels from user devices.

**Application.** Defences against SQL injection and cross-site scripting through secure coding and a secure SDLC, automated patch management, penetration testing and vulnerability scanning.

**Encryption.** AES-256 for data at rest so a compromised storage system still yields nothing readable, TLS in transit, and key management covering secure generation, storage and rotation.

**IAM.** Role-based access with least privilege, plus multi-factor authentication so stolen credentials alone are not enough.

**Endpoints.** Endpoint protection against malware and ransomware, mobile device management to enforce policy on phones, and EDR for real-time monitoring of endpoint behaviour.

## Detecting what the layers miss

For threats such as zero-day attacks, he points to behavioural analytics, machine learning and AI that look for patterns and anomalies in real time. Behavioural analytics is singled out for insider threats and account takeovers, because it flags users acting unlike themselves. Automated real-time response can block activity and isolate compromised accounts, cutting response time. Around all of it sit continuous audits, monitoring and vulnerability management, so configurations stay current and compliant.

## Two case studies, one lesson

Netflix is the positive example: a multi-layered strategy with custom tools such as Security Monkey to monitor its cloud environment, regular security testing, and automation to detect and respond faster. Capital One is the cautionary one. In 2019 its breach exposed the personal information of over 100 million people, and he attributes it to a misconfigured firewall and weak access controls. That is the real argument for the whole talk: the layers exist on paper in most organisations, and the breach happens in the one that drifted.

The best practices follow from there: regular audits, vulnerability assessments and pen tests, patch management, a zero trust model with strong access controls and MFA, continuous monitoring, and keeping up with new threats. The look ahead covers AI-driven threat detection and the need for quantum-resistant encryption such as lattice-based cryptography.

## Who should watch

Engineers moving into cloud security, developers who want to see how their part (secure code, secrets, IAM roles) fits the bigger picture, and managers drafting a security roadmap. Security practitioners will find it familiar; the runtime detection talk below is the deeper, hands-on companion for Kubernetes.

## Related Conf42 talks

- Aleksandra Drobnjak on [runtime Kubernetes threat detection with Falcosidekick](https://www.conf42.com/Kube_Native_2024_Aleksandra_Drobnjak_kubernetes_security_falcosidekick_threat_detection), at the same event.
- Fouad Mulla on [cloud security for containers, infrastructure and workloads](https://www.conf42.com/DevSecOps_2023_Fouad_Mulla_cloud_security_containers_infra_workloads) at Conf42 DevSecOps 2023.
- Josh Stella on [cloud security with Open Policy Agent](https://www.conf42.com/Open_Source_Showcase_2020_Josh_Stella_cloud_security__open_policy_agent_opa) at Conf42 Open Source Showcase 2020.

[Watch Venukumar Chirlawar's talk](https://www.conf42.com/Kube_Native_2024_Venukumar_Chirlawar_cloud_security_threat_detection_multilayered)

[Watch the talk on YouTube](https://youtu.be/Y5ykDVG2MRU).

## Watch the talk

[Securing the Cloud: Multi-Layered Protection and Advanced Threat Detection for Modern Enterprises](https://www.conf42.com/Kube_Native_2024_Venukumar_Chirlawar_cloud_security_threat_detection_multilayered) at Conf42 Kube Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

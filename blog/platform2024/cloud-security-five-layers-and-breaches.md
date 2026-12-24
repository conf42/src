# Five security layers, four breach stories, one misconfigured firewall

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/platform2024/cloud-security-five-layers-and-breaches

In short: Venukumar Chirlawar (Amazon) at Conf42 Platform Engineering 2024 on layered cloud defence, threat intelligence, IDS choices and breach lessons

The Capital One breach did not need a zero-day. A misconfigured web application firewall and weak access controls were enough to expose data on more than 100 million customers from Amazon S3. At Conf42 Platform Engineering 2024, Venukumar Chirlawar, Senior Software Development Engineer at Amazon, uses that story and three others to make the case for multi-layered cloud protection plus advanced threat detection, and to show where each layer earns its keep.

Set expectations correctly: this is a structured survey of cloud security, not a close look at any one tool. If you want a map of the territory, with the jargon unpacked, it does that job well.

## Why layers instead of one big wall?

The premise is defence in depth. "This approach ensures that even if one layer is compromised, others remain intact to protect the system," Chirlawar said at Conf42 Platform Engineering 2024. With cloud spending expected to reach $1.3 trillion by 2025, he argues, traditional perimeter models no longer cover environments that are dynamic and distributed by design.

His step-by-step build has five layers:

1. **Network:** firewalls, intrusion detection and prevention, secure protocols.
2. **Application:** secure coding, regular vulnerability assessments, patch management.
3. **Data:** encryption at rest and in transit with strong, current algorithms. AES-256 leads usage in cloud environments, ahead of RSA and TLS.
4. **Identity and access:** IAM, role-based access control, multi-factor authentication.
5. **Endpoint:** antivirus and EDR on laptops, phones and servers, which he calls the last line of defence.

The pitfalls list is short and familiar: overlooking endpoints, skipping employee training, and letting protocols go stale. He also stresses understanding the shared responsibility model with your cloud provider, which is exactly where the Capital One story went wrong.

## What does advanced threat detection add?

Layers stop known attacks; advanced persistent threats, zero-days and targeted attacks are designed to slip past them. Chirlawar walks through the stages of an APT from reconnaissance onward, with the point that early detection is what limits the damage.

Two tool families get the most time. A threat intelligence platform (TIP) aggregates feeds from open source, commercial vendors and internal logs, analyses them with correlation engines and machine learning, and turns the result into actionable intelligence: updated policies, IDS configuration, automated responses.

The intrusion detection section is the most useful for anyone choosing a product. Network-based IDS watches traffic across the infrastructure; host-based IDS watches individual machines and is better for insider threats. Signature-based detection catches known threats and misses novel ones; anomaly-based detection finds the unknown and pays for it in false positives. Passive IDS alerts a human; active IDS, better known as an IPS, blocks automatically. A hybrid that combines both detection methods and integrates with TIPs, SIEMs and firewalls gives the broadest coverage. Performance matters too: an IDS that adds latency under high traffic is a cost, not a control.

The architecture ties it together: IDS feeds the TIP, the TIP feeds intelligence back, the SIEM stores and correlates logs from both, and SOAR tools trigger predefined responses.

## What do the case studies teach?

- **Capital One, 2019:** more than 100 million customers exposed, an $80 million fine from the Office of the Comptroller of the Currency. Lesson: audit cloud configurations and tighten access controls.
- **Netflix:** fully on AWS, multi-layered security with continuous monitoring, internal tools Security Monkey and Lemur, and chaos engineering that simulates failures and breaches.
- **Sony PlayStation Network, 2011:** 77 million accounts including card details, 23 days offline, losses estimated at $171 million. Lesson: patch software and encrypt sensitive data.
- **Dropbox:** two-factor authentication, encryption at rest and in transit, regular audits, penetration testing and a bug bounty programme.

## What comes next?

Chirlawar names container escapes, misconfigured serverless permissions and supply chain attacks as the emerging threats, with zero trust, frequent audits and vendor risk management as the mitigations. Looking further out: AI-driven threat detection, and quantum-resistant encryption, since quantum computers could break RSA and ECC. His advice is to inventory current encryption now and plan the transition, including key management, before it is urgent.

## Who should watch

Platform and application engineers who own a slice of cloud security without being security specialists, and anyone who needs a vocabulary refresher before an IDS or TIP procurement. Seasoned security engineers will find little new.

## Related Conf42 talks

- Chirlawar's [companion talk on multi-layered cloud security and threat detection](https://www.conf42.com/Kube_Native_2024_Venukumar_Chirlawar_cloud_security_threat_detection_multilayered) at Conf42 Kube Native 2024.
- Aleksandra Drobnjak on [Kubernetes threat detection with Falcosidekick](https://www.conf42.com/Kube_Native_2024_Aleksandra_Drobnjak_kubernetes_security_falcosidekick_threat_detection).
- Atif Siddiqui on [cloud network segmentation in pursuit of zero trust](https://www.conf42.com/Platform_Engineering_2023_Atif_Siddiqui_cloud_network_segmentation_in_pursuit_of_zero_trust).

[Watch Venukumar Chirlawar's talk](https://www.conf42.com/Platform_Engineering_2024_Venukumar_Chirlawar_cloud_security_protection)

[Watch the talk on YouTube](https://youtu.be/sZlDzAXI5Mg).

## Watch the talk

[Enhancing Cloud Computing Security with Multi-Layered Protection and Advanced Threat Detection](https://www.conf42.com/Platform_Engineering_2024_Venukumar_Chirlawar_cloud_security_protection) at Conf42 Platform Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

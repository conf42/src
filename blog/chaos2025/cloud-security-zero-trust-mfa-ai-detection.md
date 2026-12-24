# Cloud security after the perimeter - zero trust, MFA and AI detection

Conf42 Blog, 2026-12-05. https://www.conf42.com/blog/chaos2025/cloud-security-zero-trust-mfa-ai-detection

In short: Sandeep Batchu of Microsoft at Conf42 Chaos Engineering 2025 on zero trust, MFA, AI threat detection, micro-segmentation and compliance automation in the cloud.

Perimeter security assumed there was an inside worth defending. Cloud adoption removed the walls, and Sandeep Batchu, principal software engineer at Microsoft with more than a decade securing cloud and hybrid platforms, used his Conf42 Chaos Engineering 2025 session to lay out the strategies that replace them: zero trust, strong identity, AI-assisted detection, segmentation and automated compliance.

Scope note: the session title promises controlled failure, but the talk itself is a strategy overview of modern cloud security rather than a guide to security chaos experiments. As an overview, it's tidy and well ordered.

## Never trust, always verify

Batchu frames the problem with the scale of cloud adoption and an expanding attack surface, with sophisticated multi-vector attacks that cost companies millions per incident. His first answer is zero trust: continuous verification of every user, device and application regardless of location, with multi-factor authentication, real-time monitoring and granular access control on every resource. He reports that organisations implementing zero trust have seen a 60 percent reduction in security incidents.

## Identity is the new firewall

The identity section is the most actionable. Use granular role-based permissions, just-in-time access and automated privilege management so standing admin rights stop being the default. Layer multi-factor authentication that combines biometrics, hardware tokens or time-based codes. Organisations using MFA, he says, report 99 percent fewer account compromises. If you only take one thing from the talk to your next architecture review, it's this.

## Let machines read the logs

AI and machine learning appear as accelerators for detection: tools that analyse millions of data points in real time and spot breaches earlier, and behaviour analytics that cut false positives so the security team spends its attention on genuine threats. His figures here are a 50x speed-up over manual methods and a 76 percent reduction in false positives.

He then looks further out. Post-quantum cryptography, using lattice-based or hash-based schemes, protects data against both classical and quantum attackers. Blockchain-style ledgers give tamper-proof audit trails and remove single points of failure.

## Shrink the blast radius

Micro-segmentation brings zero trust to the network: isolated segments, policies at the workload level, and much less room for an attacker to move laterally after a breach. Serverless architectures help too, with function-level isolation and event-driven security controls that remove whole classes of infrastructure vulnerability. Continuous compliance automation scans, validates and documents requirements in real time, so audit preparation stops being a quarterly fire drill.

He closes on collaboration: shared threat intelligence and coordinated incident response between companies and security researchers make everyone harder to hit.

## Who should watch

Engineers and architects who own cloud platforms and need a structured overview of the controls a modern security posture expects, or a checklist for a security review. Security specialists, and anyone looking for hands-on security chaos engineering, will want a more technical session.

## Related Conf42 talks

- [Securing the Cloud: Empowering Developers to practice Security Chaos Engineering](https://www.conf42.com/Chaos_Engineering_2021_Yury_Nino_Jhonnatan_Gil_Chaves_cloud_security_chaos_engineering) by Yury Niño and Jhonnatan Gil Chaves at Conf42 Chaos Engineering 2021.
- [Zero Trust Security: From Perimeter Defense to Continuous Verification in the Modern Enterprise](https://www.conf42.com/Machine_Learning_2025_Vaibhav_Anil_Vora_zero_trust_security) by Vaibhav Anil Vora at Conf42 Machine Learning 2025.
- [Runtime Kubernetes Security: Hands-On Threat Detection with Falcosidekick](https://www.conf42.com/Kube_Native_2024_Aleksandra_Drobnjak_kubernetes_security_falcosidekick_threat_detection) by Aleksandra Drobnjak at Conf42 Kube Native 2024.

[Watch Sandeep Batchu's talk](https://www.conf42.com/Chaos_Engineering_2025_Sandeep_Batchu_security_cloud_defense)

[Watch the talk on YouTube](https://youtu.be/u4Laz2caiYQ).

## Watch the talk

[Chaos-Driven Cloud Security: Building Resilient Defense Systems Through Controlled Failure](https://www.conf42.com/Chaos_Engineering_2025_Sandeep_Batchu_security_cloud_defense) at Conf42 Chaos Engineering 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

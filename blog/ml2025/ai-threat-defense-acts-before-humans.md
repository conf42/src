# Detect, then respond is too slow for multi-cloud attacks

Conf42 Blog, 2026-11-29. https://www.conf42.com/blog/ml2025/ai-threat-defense-acts-before-humans

In short: Trace3 Principal Architect Pradeep Kurra at Conf42 Machine Learning 2025 on AI-driven, autonomous threat defense across AWS, Azure and Google Cloud.

Polymorphic malware rewrites itself each time it runs, and the gap between an exploit being written and being used keeps shrinking. At Conf42 Machine Learning 2025, Pradeep Kurra, Principal Architect at Trace3, argued that the classic detect-then-respond loop can't keep up across AWS, Azure and Google Cloud, and that AI has to take over the first moves: correlating signals, isolating machines and locking accounts before a human opens the ticket.

He's careful about the human part, though. His closing point is that AI is a force multiplier for skilled security teams, not a magic box.

## Three capabilities, not one

Kurra splits the "AI security advantage" into three distinct things. **Real-time analysis** chews through logs, network traffic and user behaviour at a scale no analyst can. **Autonomous response** acts on detection directly, isolating infected machines or killing processes, often without waiting for approval. **Adaptive defence** learns from every attack and anomaly, where signature-based tools stay frozen until the next update.

The numbers he cites are operational ones: alert queues where most alerts are noise, a 30% cut in false positives, response times halved and incident resolution 40% faster. He presents them as typical outcomes rather than a single study, and the argument doesn't depend on the exact percentages. Fewer junk alerts means less burnout and faster attention on the real ones.

## Normal is learned, not written down

The behavioural analytics section is the clearest. Static rules ("if X, block") are known to attackers, who route around them. A model learns what normal looks like by observation instead. His examples are the ones you'd want in a runbook: a user who always logs in from Austin during working hours suddenly signs in from Singapore at midnight, or a database starts sending unusually large volumes of data outside business hours. The system flags it and acts, locking the account or isolating the device.

Zero trust is the policy frame around it: verify every user, device and request, apply least privilege, assume breach and microsegment the network to limit blast radius. AI's contribution is continuous trust evaluation through the whole session, not just at login.

## Correlation is the killer feature

Where AI earns its keep is across platforms. Kurra's example: a strange authentication attempt in Azure Active Directory, abnormal API calls in AWS and a suspicious download from a GitHub repository look like three unrelated events in three consoles. A SIEM with AI correlation tells them as one coordinated attack. SOAR then automates the response; for a phishing email that means quarantine, account lock, flagging similar messages and notifying an analyst within seconds. Alerts also arrive enriched, for example matched to the known tactics of a group like APT29, so the analyst starts with context.

He also names the native tooling: Amazon GuardDuty scanning CloudTrail for odd API activity (an admin call at 2 a.m. from a country where you have no staff), Microsoft's security center assessing vulnerabilities across compute, storage and identity, and Google Cloud Security Command Center watching containerised workloads.

## Where it's going

The industry examples cover finance (authentication anomaly detection that stopped fraudulent logins before they succeeded), healthcare (ransomware behaviour caught and endpoints isolated mid-execution) and e-commerce (separating bot traffic from shoppers during holiday DDoS). The future section points to predictive defence that closes likely attack paths early, self-healing infrastructure that rolls back to a known-good snapshot, and AI-managed quantum-resistant encryption.

His advice on getting there is incremental: start with AI-enhanced monitoring and detection, build confidence, and move towards autonomous response, while investing in the people who oversee it.

## Who should watch

Security architects and SOC leads making the case for automated response across several clouds, and platform engineers who want to know what the security team's tools are doing with their logs. It's a strategic overview rather than a detection-engineering lab.

## Related Conf42 talks

- Kennedy Torkura on [threat-informed defense with cloud attack emulation](https://www.conf42.com/Cloud_Native_2024_Kennedy_Torkura_threat_informed_defense), the testing side of detection.
- Aleksandra Drobnjak on [hands-on Kubernetes threat detection with Falcosidekick](https://www.conf42.com/Kube_Native_2024_Aleksandra_Drobnjak_kubernetes_security_falcosidekick_threat_detection).
- Birol Yildiz on [AIOps approaches to reduce alert noise](https://www.conf42.com/DevSecOps_2024_Birol_Yildiz_aiops_alert_noise).

[Watch Pradeep Kurra's talk](https://www.conf42.com/Machine_Learning_2025_Pradeep_Kurra_threat_defense_autonomous)

[Watch the talk on YouTube](https://youtu.be/B_qojxbuYSg).

## Watch the talk

[Harnessing AI for Autonomous Threat Defense in Multi-Cloud Security](https://www.conf42.com/Machine_Learning_2025_Pradeep_Kurra_threat_defense_autonomous) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

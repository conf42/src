# A layered cloud security framework, from micro-segmentation to kill switch

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/python2025/layered-cloud-security-framework-walkthrough

In short: Chakradhar Sunkesula of Compass at Conf42 Python 2025 walks through a multi-layered cloud security framework with zero trust, ML detection and API defence.

Cloud security fails at the seams between layers, so defend every layer and assume one will break. At Conf42 Python 2025, Chakradhar Sunkesula, Engineering Manager at Compass, walks through a multi-layered cloud security framework built on network segmentation, authentication, authorisation, API validation and ML-driven detection, with a kill switch and fast recovery at the end of the chain.

Honest scope: Python doesn't appear on screen, and the talk is a framework overview rather than an implementation. It is also dense with performance figures: detection accuracy, request volumes, breach reductions, ROI. Those are presented as results of the framework without the methodology behind them, so read them as the speaker's claims and judge the architecture on its own merits.

## Contain the blast radius first

The network layer is zero trust built on micro-segmentation: every subnet gets its own security context and strict, granular access policies, so an attacker who lands in one segment is stuck there. On top sits AI/ML traffic analysis that looks for attack patterns, including zero-days, and tries to cut false positives so the security team spends time on real alerts. Then a tripwire system of distributed sensors aimed at shrinking how long an attacker can stay hidden; Sunkesula contrasts an industry average of 72 days with a goal of under 24 hours.

## Identity is a stream, not a gate

Authentication gets the same treatment. Behavioural analysis classifies logins to catch anomalies that static checks miss, token and certificate validation is layered against spoofing, and a kill switch terminates compromised sessions across every connected system and device in well under a second. The point of that last piece is speed: once you know a session is bad, the clock is the enemy.

## Least privilege that keeps itself honest

Authorisation follows least privilege across many access levels, with dynamic access control that detects excess privileges and revokes them automatically, continuous auditing of access events, and real-time risk assessment over a long list of factors to adjust privileges on the fly. It is the part most teams do once at onboarding and never again, which is why it's worth seeing done continuously.

## APIs are the front door now

Because APIs are the backbone of modern applications, the framework gives them their own layer: validating every request with low latency, ML anomaly detection trained on historical API traffic and many per-request parameters, and threat intelligence from multiple external feeds refreshed frequently. Threat detection and response sit on top, with automated containment and complete incident documentation for compliance.

## Resilience is part of security

The last layer is about surviving what gets through: high uptime targets, ransomware prevention, and fast recovery compared with industry averages measured in hours. The closing slides turn to business impact (incident costs, compliance spend, insurance premiums) and future work on quantum-resistant encryption, stronger zero trust and AI-based predictive threat modelling.

## Who should watch

Security architects and platform leads who want a checklist of layers to compare against their own setup, and managers who need the vocabulary for a security roadmap. Engineers looking for concrete Python tooling or config examples won't find them here.

## Related Conf42 talks

- [Atif Siddiqui on cloud network segmentation in pursuit of zero trust](https://www.conf42.com/Platform_Engineering_2023_Atif_Siddiqui_cloud_network_segmentation_in_pursuit_of_zero_trust) (Conf42 Platform Engineering 2023), the segmentation layer in practice
- [Sandeep Batchu on next-generation cloud security strategies](https://www.conf42.com/DevOps_2025_Sandeep_Batchu_cloud_security_threats) (Conf42 DevOps 2025)
- [Vishnuvardhana Reddy Veeraballi on Cloud Security Posture Management](https://www.conf42.com/Golang_2025_Vishnuvardhana_Reddy_Veeraballi_cloud_security_cspm) (Conf42 Golang 2025)

[Watch Chakradhar Sunkesula's talk](https://www.conf42.com/Python_2025_Chakradhar_Sunkesula_cloud_security_defense)

[Watch the talk on YouTube](https://youtu.be/on88-QZzLE0).

## Watch the talk

[Revolutionizing Cloud Security with Python: AI-Driven Threat Detection and Multi-Layered Defense](https://www.conf42.com/Python_2025_Chakradhar_Sunkesula_cloud_security_defense) at Conf42 Python 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

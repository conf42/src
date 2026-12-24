# AI threat detection in Go for Azure, from logs to containment

Conf42 Blog, 2026-12-01. https://www.conf42.com/blog/golang2025/ai-threat-detection-in-go-for-azure

In short: Sudeep Shanubhog of Tential Solutions at Conf42 Golang 2025 on a Go-based, ML-driven security pipeline for Azure and preparing for quantum threats.

Signature-based detection is good at the attacks you already know and bad at the patient ones you don't. At Conf42 Golang 2025, Sudeep Shanubhog, Technical Lead and Senior Full-stack Developer at Tential Solutions, described a Go-based security framework for Microsoft Azure that uses machine learning to spot advanced persistent threats and automates containment, and looked ahead to quantum-resistant cryptography.

It is a short, high-level talk, under seven minutes, that sketches the system and its reported results rather than showing code.

## Why Go for the security pipeline

Sudeep starts with a quick Go primer for the audience: an open source language from Google, compiled to machine code, so faster than interpreted languages such as Python, with goroutines for running many tasks at once and garbage collection that handles large security data volumes without slowing down. For a system that must analyse events as they arrive, those properties are the requirement list.

## Static rules miss the patient attacker

The problem framing is the expanding attack surface of cloud adoption. Advanced persistent threats evolve beyond known patterns, so rule-based tools struggle. His framework uses machine learning and behavioural analysis to find suspicious activity, with continuous monitoring across Azure resources, anomaly detection, automated countermeasures and models that learn from every security event.

## Four stages from log to response

The architecture is the most reusable slide:

1. **Collect** Azure logs, telemetry and user activity.
2. **Pre-process** and enrich the data with threat intelligence, in parallel using Go's concurrency.
3. **Analyse** with machine learning models to detect and classify threats.
4. **Orchestrate the response**, automating containment within milliseconds to limit disruption.

It runs as a distributed system across multiple Azure regions for zero-downtime production. Sudeep reports a throughput of 12,000 security requests per second and 18.5 million security actions per day.

## The numbers, as reported

The results he cites: a 64% increase in threat detection accuracy, a 57% reduction in response time, 43% lower operational cost, 96.42% detection accuracy for advanced persistent threats and a 63% improvement in detecting novel threats. The talk does not show the evaluation behind them, so read them as the project's own figures.

## Getting ready for quantum

The forward-looking part covers three ideas: quantum-enhanced pattern recognition, predictive threat analytics, and quantum-resistant cryptography so encrypted data stays safe once quantum attacks are practical. The last is the one teams can act on today, by tracking post-quantum algorithms and planning a migration path.

## Roll it out in four steps

The adoption roadmap is short: assess to find security gaps, pilot on critical workloads, integrate across all Azure resources, then keep tuning the models with live threat intelligence.

## Who should watch

Engineers and architects on Azure who are weighing ML-based detection and want a reference pipeline shape, and Go developers curious about security workloads. If you need model details or code, this talk stays at the overview level.

## Related Conf42 talks

- [Venukumar Chirlawar on multi-layered protection and advanced threat detection](https://www.conf42.com/Kube_Native_2024_Venukumar_Chirlawar_cloud_security_threat_detection_multilayered) for modern enterprises.
- [Mathilde Raynal on quantum-resistant native Go programs](https://www.conf42.com/Golang_2021_Mathilde_Raynal_quantumresistant_native_go_programs), the hands-on version of the quantum section.
- [Vaibhav Anil Vora on zero trust security](https://www.conf42.com/Machine_Learning_2025_Vaibhav_Anil_Vora_zero_trust_security), from perimeter defence to continuous verification.

[Watch Sudeep Shanubhog's talk](https://www.conf42.com/Golang_2025_Sudeep_Shanubhog_security_cloud_adaptive)

[Watch the talk on YouTube](https://youtu.be/ZqPrTuV9WCs).

## Watch the talk

[AI-Powered Real-Time Security in Golang: Enhancing Microsoft Cloud Services Protection with Adaptive Learning and Quantum Integration](https://www.conf42.com/Golang_2025_Sudeep_Shanubhog_security_cloud_adaptive) at Conf42 Golang 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

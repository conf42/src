# AI in the cloud lands on the SRE's desk, ethics included

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/sre2025/ai-in-cloud-security-ops-ethics-sre

In short: Sanjeev Pellikoduku of SLB at Conf42 SRE 2025 on the security, operations and ethics work SREs inherit when AI moves into cloud systems.

When a company bolts AI onto its cloud platform, the reliability team inherits three new problems at once: protecting training data and models, operating a stack that behaves less predictably, and answering for whether the system is fair. At Conf42 Site Reliability Engineering (SRE) 2025, Sanjeev Pellikoduku, Senior Cloud Software Engineer at SLB, mapped all three and argued that the fix is the same every time: get SRE involved at design time, not after launch.

This is a survey talk. It moves quickly across security, operations and governance rather than drilling into one implementation, so treat it as a checklist for an AI readiness review.

## Security means protecting the model, not just the box

Sanjeev puts data privacy at the top of the list. Teams struggle to protect sensitive training data while keeping models accurate, and the models themselves need defending against adversarial attacks that try to manipulate outputs or extract confidential information.

The countermeasures he walks through are the privacy-preserving toolkit: homomorphic encryption, which allows computation on encrypted data without decrypting it; secure enclaves that give hardware-level isolation for model inference; and differential privacy, a mathematical framework that limits how much any individual record leaks while keeping the data useful. None of these is free in performance terms, and part of the SRE job is keeping the system fast while they are switched on.

## Operating AI needs more AI

On the operations side, the challenges are familiar but sharper: integration debt, deployment difficulty, monitoring gaps and cost that is hard to predict. His operational answers are AI-powered monitoring with predictive anomaly detection and automated remediation, a service mesh for visibility and control across microservices, MLOps frameworks to streamline model deployment and versioning, and dynamic resource allocation to keep GPU and compute spend in check.

The slogan he uses for the AIOps piece is simple: use AI to manage AI. It is also the most quietly recursive idea of the conference, and it works only if someone still watches the watcher.

## Ethics is an operational concern

The section that sets this talk apart is ethics, framed as four pillars: fairness and bias mitigation, explainability and transparency, regulatory compliance, and human oversight. Sanjeev's point is that SREs cannot hand this off entirely. They need to work alongside ethics specialists and data scientists, because the controls (model documentation, bias detection, explainability tooling) live in the same pipelines SREs already run.

## What early involvement buys

The case study is a financial services AI transformation. The lesson Sanjeev draws is that the key to its success was involving SRE early in the AI system design, so reliability and security requirements were addressed from the start rather than retrofitted. He reports operational costs dropping by 31% alongside the improvements.

His best-practice list closes the loop: shift security left with automated scanning of AI components, define cloud resources and model deployments as infrastructure as code for versioning and fast recovery, integrate AIOps for intelligent monitoring and remediation, and set up regular knowledge sharing between data science and SRE teams.

## Who should watch

SREs and platform leads about to take on an AI workload, and engineering managers who need a structured list of what "AI-ready" should mean for security, operations and governance. Specialists in any one of these areas will want a deeper talk on their slice; the value here is seeing all three side by side.

## Related Conf42 talks

- [Ethical Data Engineering: Privacy, Bias, and Fairness in AI Systems](https://www.conf42.com/Machine_Learning_2025_Arun_Vivek_Supramanian_privacy_engineering_ethical) by Arun Vivek Supramanian goes deeper on the data side of the ethics pillars.
- [How AIOps Drives Operational Resilience on AWS](https://www.conf42.com/DevSecOps_2024_Indika_Wimalasuriya_aiops_resilience_aws) by Indika Wimalasuriya shows the "AI managing AI" idea on a concrete cloud.
- [Ethical AI in Healthcare: Bias, Privacy, and Trust in Kube-Native Systems](https://www.conf42.com/Kube_Native_2025_Venus_Garg_ethical_ai_trust) by Venus Garg applies similar principles in a regulated domain.

[Watch Sanjeev Pellikoduku's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Sanjeev_Pellikoduku_ai_driven_cloud)

[Watch the talk on YouTube](https://youtu.be/EPPlnrgrfnY).

## Watch the talk

[AI-Driven Cloud Solutions: Overcoming Challenges and Ensuring Ethical Deployment in Site Reliability Engineering](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Sanjeev_Pellikoduku_ai_driven_cloud) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

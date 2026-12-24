# Error budgets and safe chaos for healthcare AI systems

Conf42 Blog, 2026-12-01. https://www.conf42.com/blog/sre2025/error-budgets-for-healthcare-ai

In short: Peeyush Khandelwal at Conf42 SRE 2025 on SLOs, sandboxed chaos experiments, tiered error budgets and GitOps for AI systems in clinical settings.

A diagnostic model that drifts quietly is worse than one that crashes loudly, because nobody pages for it. At Conf42 Site Reliability Engineering 2025, Peeyush Khandelwal, who has more than 20 years of IT experience in US healthcare, presented a playbook for running AI in clinical systems with SRE practice: SLIs that include clinical signals, chaos engineering in sandboxes, error budgets tiered by clinical risk, and GitOps for compliance.

The framing is that healthcare AI sits between two forces: AI evolves fast, and healthcare infrastructure is built on safety and stability. Regulators treat many of these systems as medical devices, which constrains how you update, monitor and test them.

## Measure clinician overrides, not just accuracy

The SLI section is the most original part. Peeyush groups indicators into three buckets:

- **Technical**: inference latency under 200 ms, model drift kept below 0.5%, batch completion at 99.9%, and supporting API availability at 99.95%.
- **Clinical**: diagnostic suggestion accuracy, documentation completeness, and clinician override frequency.
- **Operational**: time to detect variance, recovery time objectives, incident response time, change failure rate.

He reports that in one project, tracking how often clinicians overrode the model was more informative than raw model accuracy, because it directly measured trust and eventual adoption. That is a metric any team shipping AI to experts could steal.

## Chaos engineering, but in a sandbox first

He acknowledges that chaos engineering in a hospital sounds alarming. The approach is graduated: fault injection starts in isolated sandboxes with synthetic patient data, every step is reviewed by clinical experts before anything nears pre-production, and more aggressive failure modes are tried only as confidence grows. The payoff example is a cascading-failure risk in a sepsis decision model that would have gone unnoticed without simulated faults.

## Spend error budget where the risk is low

Error budgets are allocated by the clinical impact of each component. A model writing post-visit summaries gets a looser budget than one recommending oncology treatment. Alerting is tiered by burn rate, and deployment pace follows the remaining budget. One hospital saw a 64% reduction in non-actionable alerts after adopting it, and the tiering let teams move faster in low-risk areas while locking down components that influence clinical decisions.

## Models degrade, so verification never stops

Because real-world data keeps changing, Peeyush treats verification as a pipeline: validation against benchmark datasets before deployment, shadow deployments running new models alongside live ones, canary rollouts with rollback triggers, and live drift monitoring with edge-case flagging. Clinician panels review edge cases before full rollout. He cites a 72% drop in model-related incidents at one organisation using this multi-stage approach.

GitOps ties it together for auditors: versioned infrastructure as code, declarative configuration, automated compliance checks, clinical sign-off in the pipeline and automatic rollback on SLO violations, with Argo CD and Flux named as the tooling some hospital networks use.

## Who should watch

SREs and platform teams moving into regulated domains, and ML engineers whose models are about to meet clinicians. The case-study figures are aggregated across institutions, so take them as direction; the SLI taxonomy and the risk-tiered error budgets are the parts to copy.

## Related Conf42 talks

- [Kyle Shelton on implementing chaos engineering in a risk-averse culture](https://www.conf42.com/Chaos_Engineering_2024_Kyle_Shelton_risk_averse_culture) at Conf42 Chaos Engineering 2024.
- [Smita Verma on building resilient, secure telemedicine platforms in Go](https://www.conf42.com/Golang_2025_Smita_Verma_telemedicine_security_resilience) at Conf42 Golang 2025.

[Watch Peeyush Khandelwal's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Peeyush_Khandelwal_implementing_ai_driven), part of [Conf42 SRE 2025](https://www.conf42.com/sre2025).

[Watch the talk on YouTube](https://youtu.be/_SQGoTAUCoo).

## Watch the talk

[Implementing AI-Driven Observability: SRE Practices for Reliable Healthcare Systems](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Peeyush_Khandelwal_implementing_ai_driven) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

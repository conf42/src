# Adding AI to SRE practice is an evolution, so start small and scale

Conf42 Blog, 2026-11-29. https://www.conf42.com/blog/sre2025/ai-in-sre-start-small-then-scale

In short: Umamaheswarareddy Chintam of Calance at Conf42 SRE 2025 on AI for observability, anomaly detection, chaos testing and postmortems in cloud-native platforms.

Static thresholds tell you a disk is 90% full; they do not tell you it will be full on Thursday. Umamaheswarareddy Chintam, a solutions architect at Calance, built his Conf42 SRE 2025 talk around that gap: how AI moves SRE practice from reactive, rule-based alerting towards predictive and automated operations on cloud-native platforms, and why the rollout should be "evolution, not a revolution."

## From static rules to learned baselines

He contrasts the two worlds. Traditional SRE means manual incident workflows, monitoring that only reflects current status, static rule-based alerts and after-the-fact historical analysis. The AI-assisted version adds automation and self-healing, forecasting of likely issues, intelligent alerting with dynamic priorities, and pattern recognition. He quotes improvements of 25% in MTTR and around 30% in service availability, figures from the talk's abstract and slides rather than a measured case of his own.

## A pyramid for observability

His model for AI-driven observability is a pyramid, built bottom up: comprehensive telemetry that keeps the signal-to-noise ratio high, machine learning that sets automated baselines with dynamic thresholds that adapt to seasonality and growth, pattern recognition that finds non-obvious links between seemingly unrelated services, and at the top context-aware dashboards that highlight the metrics that matter. Anomaly detection follows the same loop: learn normal operation, monitor continuously, detect deviations, refine the model from feedback to cut false positives.

## Let AI pick the chaos experiments

The section that stands out applies AI to chaos engineering. Algorithms analyse service dependencies to find critical failure points and design experiments with the most learning value. Experiments run in low-traffic windows with safety mechanisms against cascading impact. Real-time analysis compares actual resilience against what the models predicted, and discovered weaknesses trigger remediation workflows.

He pairs it with NLP for postmortems: transcribing and organising incident communication, matching incidents to earlier ones, extracting causal relationships from technical discussion for root cause analysis, and updating runbooks and documentation automatically.

## A payments case and a rollout plan

The case study is a financial services payment platform where, in his figures, downtime cost around $150K per hour, MTTR dropped from 45 to 12 minutes after predictive models were added, and savings came to $3.2 million. He then covers capacity planning as a loop: historical analysis, demand prediction, scenario modelling, automated provisioning.

The adoption plan is the part to keep: assess current SRE maturity and find gaps, start with small experiments, build cross-functional skills, then scale across the organisation. Measure the impact as you go.

## Integration is part of reliability

The final section draws on his integration background: APIs between front ends and back ends, iPaaS options such as MuleSoft and Azure Logic Apps, SAP Integration Suite, and API management as an SRE concern for uptime and scale. AI helps here too, for example by correlating latency across microservices to find the slow one.

## Who should watch

SRE leads drafting an AI roadmap who want a broad catalogue of use cases and a staged adoption plan. It is a survey across many topics rather than a deep build on one, with no demos.

## Related Conf42 talks

- Umamaheswarareddy Chintam's other Conf42 talk, on [AI and cloud integration](https://www.conf42.com/Golang_2025_Umamaheswarareddy_Chintam_ai_integration_cloud) at Conf42 Golang 2025.
- Michele Dodic on [chaos experiments under the lens of AIOps](https://www.conf42.com/Chaos_Engineering_2022_Michele_Dodic_chaos_experiments_under_the_lens_of_aiops).
- Indika Wimalasuriya on [AIOps for resilience on AWS](https://www.conf42.com/DevSecOps_2024_Indika_Wimalasuriya_aiops_resilience_aws).

[Watch Umamaheswarareddy Chintam's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Umamaheswarareddy_Chintam_enhancing_sre_practices)

[Watch the talk on YouTube](https://youtu.be/xdZhD50fCyw).

## Watch the talk

[Enhancing SRE Practices with AI: Building More Resilient Cloud-Native Platforms](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Umamaheswarareddy_Chintam_enhancing_sre_practices) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

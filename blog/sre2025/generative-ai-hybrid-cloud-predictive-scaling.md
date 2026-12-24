# Generative AI as an operator for hybrid cloud, from scaling to fixes

Conf42 Blog, 2026-11-30. https://www.conf42.com/blog/sre2025/generative-ai-hybrid-cloud-predictive-scaling

In short: Cognizant's Vijayakumar Jayaseelan at Conf42 SRE 2025 on using generative AI for predictive scaling, security and self-healing across on-prem and cloud.

Black Friday is the oldest capacity planning problem in the book, and Vijayakumar Jayaseelan used it to frame a newer answer. At Conf42 Site Reliability Engineering 2025, the Senior Manager and Principal Architect at Cognizant argued that generative AI can move hybrid cloud operations from reactive to proactive: forecasting demand from historical metrics and logs, scaling resources across on-prem and public cloud before the spike, and remediating issues it finds in the logs.

It's a short, high-level talk, closer to an architecture briefing than a demo. No specific product is shown.

## Why the old way falls short in hybrid

Jayaseelan describes the hybrid setup most enterprises have: on-prem data centres with high control and limited scalability, public cloud (AWS, Google Cloud, Azure) with consumption pricing, and a network topology between them that needs careful tuning and consistent security policy. Traditional management fails it in three ways: manual provisioning that can't keep pace with demand, static allocation that leaves either idle capacity or bottlenecks, and reactive troubleshooting that only starts after users notice.

## Four jobs for the model

The talk splits AI's role into four areas:

- **Predictive workload management.** Models read historical metrics and logs, forecast demand before it spikes, and scale resources up and down across the hybrid estate.
- **Security.** Behavioural anomaly detection, continuous verification in a zero-trust model, automated containment, and generative AI producing synthetic attack scenarios to test defences.
- **Network optimisation.** Real-time analysis of traffic between on-prem and cloud, with dynamic path selection and distribution across regions or zones.
- **Automated decisions.** Generating and tuning infrastructure-as-code templates (Terraform, Ansible, Kubernetes), detecting errors in logs and remediating them, and spotting resource-hungry long-running queries for tuning.

The synthetic attack idea is the most interesting of the four: using the model's generative side to rehearse attacks rather than only to classify logs.

## The figures to check against your own estate

The talk cites up to 35% lower infrastructure cost from predictive scaling, up to 40% lower latency from network optimisation and up to 80% less manual intervention, plus three anonymised examples: a bank cutting infrastructure cost by 30%, a hospital network speeding patient data access by 45%, and an auto parts maker reaching 99.99% production uptime. None of the setups are described in detail, so treat the numbers as motivation for a pilot rather than a benchmark.

## Start small and keep a human in the loop

The challenges section is the part worth copying into a design doc. Integration complexity: adopt incrementally, starting with one well-defined workload that has measurable optimisation potential. Skill gaps: train internally, use managed services for the specialised AI parts, and build cross-functional teams. Trust: make AI decisions transparent with human oversight during the initial phase. Data quality: governance, cleansing and continuous validation, because the model is only as good as the telemetry it reads. He ends with edge computing converging with AI-optimised hybrid cloud as the next step.

## Who should watch

Infrastructure leads in enterprises running both data centres and public cloud who want a map of where AI could plug into operations. Hands-on SREs will want to pair it with something more concrete.

## Related Conf42 talks

- Satish Manchana on [compliance-aware platform engineering for hybrid cloud in regulated finance](https://www.conf42.com/Platform_Engineering_2025_Satish_Manchana_aware_regulated_hybrid).
- Rafal Leszko on [five levels of high availability, from multi-instance to hybrid cloud](https://www.conf42.com/Site_Reliability_Engineering_2021_Rafal_Leszko_high_availability_multiinstance_hybrid_cloud).
- Indika Wimalasuriya on [choosing an AIOps approach for predictive maintenance on AWS](https://www.conf42.com/Incident_Management_2024_Indika_Wimalasuriya_17_aiops_aws_maintenance).

[Watch Vijayakumar Jayaseelan's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Vijayakumar_Jayaseelan_harnessing_generative_ai)

[Watch the talk on YouTube](https://youtu.be/ZJ21vlXvfS8).

## Watch the talk

[Harnessing Generative AI to Optimize Hybrid Cloud Workloads and Infrastructure Management](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Vijayakumar_Jayaseelan_harnessing_generative_ai) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

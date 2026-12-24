# Where AI fits in clinical trial statistical programming

Conf42 Blog, 2026-12-05. https://www.conf42.com/blog/cloud2025/ai-in-clinical-trial-statistical-programming

In short: Vamsi Upputuri of Gilead Sciences at Conf42 Cloud Native 2025 on AI and ML across clinical trials, from recruitment to CDISC mapping and submissions.

Clinical trials are a data pipeline with a regulator at the end of it. At Conf42 Cloud Native 2025, Vamsi Upputuri, Senior Statistical Programmer at Gilead Sciences, walked through where AI and machine learning now sit in that pipeline, from finding eligible patients to mapping data onto regulatory standards and assembling submissions.

It is a domain talk rather than an infrastructure one, and a fast one: a tour of use cases, each paired with an improvement figure. For engineers outside life sciences, it is a rare look at what statistical programming in drug development actually involves.

## Recruitment and safety

Patient recruitment is one of the hardest parts of any trial. Vamsi describes predictive analytics and matching algorithms that read electronic health records and genetic data to find candidates who meet the protocol, citing a 37% reduction in screening failures and faster enrolment, with a cardiovascular trial as the example.

Safety is the second theme. Instead of manual review against fixed thresholds, models scan patient records, trial data and real-world evidence for hidden patterns such as drug interactions linked to adverse events. His example is again cardiovascular: models flagging patients at risk of arrhythmia from subtle ECG changes, so clinicians can adjust treatment before complications arise.

## Data quality and monitoring

The middle of the talk is about the unglamorous work: ML-based extraction from structured and unstructured source documents, automated quality control that flags inconsistencies in incoming data streams, and real-time detection of protocol deviations. Risk-based monitoring decides which trial sites need a visit and which can be monitored remotely, which he links to a 25% cut in site monitoring cost.

## Standards and submissions

For a statistical programmer, the regulatory section is the core. Vamsi describes automation that applies CDISC standards consistently across study data, deep learning models for mapping data to those standards, automated validation checks, and NLP that reviews regulatory text and clinical documents for gaps before they go out. He ties this to faster validation and shorter submission timelines.

## Reading the numbers

Almost every slide carries a percentage: 45% shorter trial durations, 83% accuracy predicting adverse events, 94% accuracy on compliance checks. The talk presents these as industry results without naming the studies, and a few metrics are quoted with different values on different slides. Treat them as indicators of where the field is pushing, and check the primary literature before quoting any of them in a planning document.

His closing advice is more durable than the figures: a roadmap covering infrastructure, workflow training and phased deployment; close collaboration between clinical, IT and regulatory teams; and continuous validation of models for accuracy and bias. He points to federated learning, real-world evidence integration and automated trial design as what comes next.

## Who should watch

Engineers building data platforms for pharma or biotech, and data scientists moving into regulated work who want to know where the compliance pressure points are. If you need implementation detail, pair it with the platform talks below.

## Related Conf42 talks

- [Lalitha Potharalanka on building clinical research platforms](https://www.conf42.com/Platform_Engineering_2025_Lalitha_Potharalanka_research_clinical_manual) at Conf42 Platform Engineering 2025.
- [Amit Taneja on AI-driven platforms for drug discovery](https://www.conf42.com/Platform_Engineering_2024_Amit_Taneja_pharma_aidriven_discovery) at Conf42 Platform Engineering 2024.
- [Ocean Coldiron on evals for an LLM that writes clinical configuration](https://www.conf42.com/MLOps_2026_Ocean_Coldiron_evals_clinical_configuration) at Conf42 MLOps 2026.

[Watch Vamsi Upputuri's talk](https://www.conf42.com/Cloud_Native_2025_Vamsi_Upputuri_biotech_analysis_compliance), part of [Conf42 Cloud Native 2025](https://www.conf42.com/cloud2025).

[Watch the talk on YouTube](https://youtu.be/n1hF5E7RFMM).

## Watch the talk

[AI-Powered Clinical Trials: Transforming Statistical Programming for Speed, Compliance, and Precision](https://www.conf42.com/Cloud_Native_2025_Vamsi_Upputuri_biotech_analysis_compliance) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

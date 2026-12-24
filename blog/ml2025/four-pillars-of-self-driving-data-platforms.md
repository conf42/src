# Four pillars of a self-driving data platform

Conf42 Blog, 2026-12-01. https://www.conf42.com/blog/ml2025/four-pillars-of-self-driving-data-platforms

In short: Microsoft engineer Madhuri Koripalli at Conf42 Machine Learning 2025 on metadata intelligence, self-healing pipelines, predictive scaling and embedded governance.

The 2am page for a pipeline that broke because someone upstream added a column is the job most data engineers would happily hand to a machine. Madhuri Koripalli, a software engineer at Microsoft, made the case at [Conf42 Machine Learning 2025](https://www.conf42.com/ml2025) for a self-driving data platform built on four pillars: metadata intelligence, self-healing pipelines, predictive resource optimisation and embedded governance.

It is a conceptual, framework-level talk with plenty of reported metrics and friendly analogies (a librarian, an immune system, an autopilot, a guardian). There is no reference implementation, so take it as a design vocabulary and a set of targets.

## Why manual data management loses

The argument starts with growth. Global data volumes are heading for zettabytes, a large share of new data needs real-time processing, and IoT streams don't wait for a nightly batch. You can't hire enough people or write enough static scripts to keep up, so the platform itself has to take on the routine work.

## Metadata stops being documentation

The first pillar turns metadata from a passive catalog into an active layer that tags, classifies and connects data sets automatically. Koripalli reports outcomes organisations have seen: 62% faster data discovery, 72% fewer data quality issues, 43% more stakeholder trust in data and project delivery 2.7 times faster.

Her case study is an e-commerce retailer that used AI-generated product metadata. Search for "waterproof jacket" and the engine understands synonyms and related features. Reported results: 37% better search relevance, a 24% higher conversion rate, 19% fewer returns and 29% larger orders. It's a nice reminder that metadata work shows up on the revenue line, not only in the data team's backlog.

## Pipelines that fix the boring failures themselves

The self-healing pillar has four steps. Detect anomalies against a learned normal, such as a batch half its usual size or a file that never arrived. Adapt to changes like a new upstream column by mapping schemas from metadata or ignoring extra fields until it learns how to handle them. Remediate known failure patterns automatically, for example retrying a timed-out job on a backup server or switching to a secondary source when data arrives corrupted. Then learn from each incident.

The pay-off she describes is fewer overnight alerts, dashboards that are still fresh at 6am, faster recovery because the system has already isolated the problem, and ops teams that don't grow linearly with data volume. She cites a McKinsey finding that advanced self-healing systems can cut operational costs by up to 30%.

## Scale before the spike, not after

Predictive optimisation learns usage cycles (the 9am dashboard rush, month-end batch jobs), forecasts demand, provisions ahead of time and scales down on quiet weekends, then compares prediction to reality and retrains. Her umbrella analogy fits: you pack it because the forecast said rain.

The reported numbers are bold: 43.8% better resource utilisation than threshold-based autoscaling, over-provisioning down from about 61% to 12.3%, about $476K a year saved for mid-sized deployments, 380% first-year ROI, 76.2% fewer SLA violations and 3.2 times more workload variability absorbed without degradation.

## Governance as a glass box

The fourth pillar automates detection and classification of sensitive data (columns that look like social security numbers, data sets with health information), enforces masking, encryption and role-based access at runtime, monitors for odd access like heavy sensitive queries at 2am, and explains every automated action. Her phrase for the goal is a glass box rather than a black box.

Reported metrics include 67% less audit preparation time, 94.8% accuracy in classifying sensitive data, data access requests dropping from about nine and a half days to about 12 minutes, and new regulations implemented in 26 days instead of 97.

## Who should watch

Data platform engineers and architects building the case for automation, and managers who need numbers to frame it. Treat the metrics as figures gathered from various reports and studies rather than from one system you can inspect; the talk doesn't break down where each comes from.

## Related Conf42 talks

- [Beyond manual firefighting: building self-healing data pipelines with AI](https://www.conf42.com/Platform_Engineering_2025_Lakshmi_Srinivasarao_Kothamasu_firefighting_manual_pipelines), Lakshmi Srinivasarao Kothamasu (Fidelity Investments), Conf42 Platform Engineering 2025
- [GDPR and beyond: demystifying data governance challenges](https://www.conf42.com/Machine_Learning_2024_Antonio_Murgia_Francesco_Valentini_gdpr_beyond_data), Antonio Murgia (Agile Lab), Conf42 Machine Learning 2024
- [RAG for data engineers: why your metadata is the missing piece](https://www.conf42.com/Large_Language_Models_LLMs_2026_Varun_Joshi_rag_metadata), Varun Joshi (AWS), Conf42 Large Language Models 2026

[Watch Madhuri Koripalli's talk](https://www.conf42.com/Machine_Learning_2025_Madhuri_Koripalli_self_optimizing_systems)

[Watch the talk on YouTube](https://youtu.be/UlfdECiRYhc).

## Watch the talk

[AI-Driven Data Platforms: The Transition from Manual Management to Self-Optimizing Systems](https://www.conf42.com/Machine_Learning_2025_Madhuri_Koripalli_self_optimizing_systems) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

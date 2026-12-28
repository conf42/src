# Building Adaptive AML Alert Prioritization Pipelines with Machine Learning

A talk at [Conf42 DevOps 2027](https://www.conf42.com/devops2027) by [Daisy Awuor Ouko](https://www.conf42.com/speaker_Daisy_Awuor_Ouko) (Senior Consultant @ EY), January 21 2027. Page: https://www.conf42.com/DevOps_2027_Daisy_Awuor_Ouko_aml_alert_pipelines

## Abstract

Anti-Money Laundering (AML) monitoring systems generate large volumes of alerts, creating investigation bottlenecks and increasing operational costs. Traditional rule-based screening and first-in-first-out queues often struggle to prioritize cases according to their actual financial crime risk.

This session explores a proposed cost-sensitive machine learning framework built around three capabilities: cost-sensitive classification, risk-based alert ranking, and adaptive learning through analyst feedback. The framework considers transaction characteristics, customer information, historical alert patterns, investigation effort, and the consequences of incorrect decisions.

The discussion focuses on operational architecture, model validation, drift monitoring, feedback-driven refinement, and controlled deployment. A three-stage implementation strategy covers shadow-mode evaluation, analyst-assisted prioritization, and full risk-based queue management.

The proposed evaluation uses four operational metrics: analyst workload reduction, suspicious activity recall at fixed investigation capacity, investigation cost per alert, and time to high-risk case escalation.

Attendees will gain practical insights into designing reliable and maintainable AML pipelines that incorporate automation, explainable risk scores, continuous model improvement, and human oversight without compromising regulatory accountability.

## How to cite this talk

Daisy Awuor Ouko, "Building Adaptive AML Alert Prioritization Pipelines with Machine Learning", Conf42 DevOps 2027, January 21 2027. https://www.conf42.com/DevOps_2027_Daisy_Awuor_Ouko_aml_alert_pipelines

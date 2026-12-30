# FinOps for Clinical AI: Cutting Cost and Carbon from Model Serving to SAP Concur

A talk at [Conf42 FinOps 2027](https://www.conf42.com/finops2027) by [Himabindu-Sangubhatla](https://www.conf42.com/speaker_HimabinduSangubhatla) (SAP FICO CONSULTANT @ K Force), February 4 2027. Page: https://www.conf42.com/FinOps_2027_HimabinduSangubhatla_clinical_carbon_concur

## Abstract

Healthcare organizations are scaling two cost-intensive platforms at once. The first is clinical AI embedded in care workflows. The second is SaaS expense platforms such as SAP Concur, which track healthcare professional (HCP) spend under Sunshine Act / Open Payments and EFPIA requirements. Without deliberate architecture, both can drive runaway compute, storage, and integration costs. This session presents a FinOps blueprint for connecting the two efficiently, compliantly, and sustainably.

We begin with the integration layer, where much of the hidden spend lives. Attendees will see how HCP profiles are provisioned through API and batch integrations from HCM, credentialing, and CRM systems. Identifiers such as NPI, specialty, Fair Market Value tier, and regulatory flags then drive transfer-of-value attribution, policy validation, and ERP settlement. We show how webhook-driven designs replace continuous polling, cutting wasted API calls and idle compute.

Next, we explore architecture choices that improve cost efficiency without compromising care. Decoupled microservices keep financial failures from affecting clinical systems. A unified RBAC mapping layer reduces duplicated identity infrastructure. On the AI side, we cover:

- INT8 model quantization, which reduces memory and power use by up to 75%
- edge computing for sub-10ms inference latency
- Redis caching and asynchronous message queues
- tiered storage for compliance records that must be retained but are rarely accessed

We then address GreenOps practices, including carbon-aware scheduling of model retraining and regulatory reporting jobs during lower-carbon, off-peak windows.

Finally, we examine governance. This includes segregating PHI from financial data under HIPAA and GDPR, allocating shared costs fairly across clinical and finance teams, and reducing administrative burden on clinicians. Attendees will leave with a practical playbook for making healthcare AI and compliance platforms both financially accountable and environmentally responsible.

## How to cite this talk

Himabindu-Sangubhatla, "FinOps for Clinical AI: Cutting Cost and Carbon from Model Serving to SAP Concur", Conf42 FinOps 2027, February 4 2027. https://www.conf42.com/FinOps_2027_HimabinduSangubhatla_clinical_carbon_concur

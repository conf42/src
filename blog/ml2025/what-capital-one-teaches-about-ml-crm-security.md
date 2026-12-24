# What Starbucks, Mayo Clinic and Capital One teach about ML security

Conf42 Blog, 2026-11-29. https://www.conf42.com/blog/ml2025/what-capital-one-teaches-about-ml-crm-security

In short: Okta's Nagasruthi Kattula at Conf42 Machine Learning 2025 on ML-driven security in cloud CRM systems, from Starbucks to the Capital One breach.

The 2019 Capital One breach started with a misconfigured web application firewall and a server-side request forgery against the AWS metadata service. At Conf42 Machine Learning 2025, Nagasruthi Kattula, Manager of Software Engineering at Okta, used it as the cautionary middle of a talk about ML-driven security in cloud CRM systems, with Starbucks, Mayo Clinic and JPMorgan Chase as the case studies on the other side of the ledger.

The thesis is the shift from reactive to proactive: rules that wait for a human to update them versus models that learn behaviour, predict threats and adjust access on the fly.

## Four building blocks

Kattula's architecture has four components that recur in every case study: **threat detection** (models flagging anomalous behaviour), **access intelligence** (adaptive authentication that tightens requirements as risk rises), **data protection** (automatic classification of sensitive data plus encryption) and **security orchestration** (coordinated response across systems). She contrasts them with the status quo of manual threat detection, static access controls and security tools that work in silos per platform.

## Starbucks: classify at ingestion

The Starbucks example runs on Salesforce. Data is classified as it's ingested, field-level encryption follows the classification, and Einstein Analytics models correlate security events with customer behaviour. The talk cites more than 30,000 locations, over 87 million customer records and anomaly detection across more than 250,000 user accounts, built on Salesforce Shield with custom extensions. The design idea worth stealing: protection scales with customer interactions because it's attached to the data, not bolted onto the app.

## Capital One: what a model might have caught

Kattula's reading of the breach is specific. The attacker used SSRF to reach the metadata service, obtained temporary IAM credentials and exfiltrated over 100 million customer records without being detected. Her argument is that three ML-backed controls could have broken that chain: behavioural analysis of unusual IAM credential use, continuous scanning for misconfiguration and drift (the firewall), and context-aware access decisions that demand extra verification when a request pattern looks wrong. That's a hypothesis rather than a post-mortem finding, and she presents it as such: analysis suggests ML could have prevented it.

## Mayo Clinic and JPMorgan Chase: scale and plumbing

The healthcare case, on Microsoft Cloud for Healthcare, reports automatic classification of protected health information at 99.3% accuracy across 23 million patient records, continuous HIPAA compliance scanning over 8.4 TB of daily data, and models that improved from 76% to over 98% accuracy through operational feedback. The JPMorgan Chase case is a multi-cloud split: AWS for transaction anomaly detection, Google Cloud for model training with federated learning, Azure for customer-facing adaptive authentication, all tied together by a central orchestration layer that normalises telemetry from each provider. Kattula cites more than 5,000 security models and an average of three minutes to act on an identified threat. These are reported figures from the talk; there's no source slide to check them against.

## Start with one well-defined problem

Her implementation framework is four steps: assess current controls and data flows, develop and baseline the models, design the integration architecture, and stand up governance with guardrails, performance monitoring and bias detection. Her advice is to pick a well-defined problem, set success metrics, and grow from there.

## Who should watch

Security and CRM platform teams, especially anyone running Salesforce or a multi-cloud estate, who want named examples to bring into an architecture review. It's a case-study tour, not a hands-on build; you'll leave with patterns, not configs.

## Related Conf42 talks

- Nader Zaveri and Brandan Schondorfer on [cloud metadata abuse by threat actors](https://www.conf42.com/Cloud_Native_2023_Nader_Zaveri_Brandan_Schondorfer_cloud_metadata_abuse_threat_actors), the attack class behind the Capital One story.
- Chakra Gadige on [architecting CRM resilience on Kubernetes](https://www.conf42.com/Kube_Native_2025_Chakra_Gadige_crm_resilience_secure).
- Samikya Reddy Balguri on [zero trust for incident management](https://www.conf42.com/Incident_Management_2024_Samikya_Reddy_Balguri_41_zero_trust_cyber).

[Watch Nagasruthi Kattula's talk](https://www.conf42.com/Machine_Learning_2025_Nagasruthi_Kattula_security_crm_cloud)

[Watch the talk on YouTube](https://youtu.be/dXgTo2JrTbg).

## Watch the talk

[AI-Powered Cloud Security: Lessons from Enterprise CRM Implementations](https://www.conf42.com/Machine_Learning_2025_Nagasruthi_Kattula_security_crm_cloud) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

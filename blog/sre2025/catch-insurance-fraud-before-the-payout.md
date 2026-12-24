# Catch insurance fraud before the payout, not after

Conf42 Blog, 2026-12-01. https://www.conf42.com/blog/sre2025/catch-insurance-fraud-before-the-payout

In short: Sasidhar Reddy Somula at Conf42 SRE 2025 on streaming ML fraud screening for Michigan MCCA reimbursement claims, with privacy-preserving federated learning.

Most insurance fraud is found after the money has left the building, and recovering it is slow, expensive and often impossible. At Conf42 Site Reliability Engineering 2025, Sasidhar Reddy Somula made the case for moving the check upstream: score every claim in real time with machine learning, before payment, and treat the scoring pipeline as a production system with SRE discipline around it.

His example is a specific and unusual one: reimbursement claims to the Michigan Catastrophic Claims Association (MCCA), which covers auto insurance claims above standard coverage thresholds. High value per claim makes it a magnet for organised schemes involving providers, attorneys and claimants working together.

## Rules age faster than fraudsters

The talk opens with the familiar failure of legacy detection. Manual review does not scale to thousands of claims per week. Rule-based systems are outdated quickly and are easy to route around once someone learns the thresholds. Data sits in silos, so no single reviewer sees the pattern across claims. The result, as Sasidhar puts it, is that most fraud is detected post-payment and some is never caught.

Machine learning helps because it learns patterns rather than encoding yesterday's ones, and because it can link claims that look unrelated in isolation. That second point matters most for organised fraud, where each individual claim may look fine.

## Three model families, one claim

Sasidhar walks through the model types he sees in this kind of system:

- **Computer vision** over medical images, photos and scanned documents, to spot tampering and duplicates.
- **Sequence and pattern models** over claim histories, treatment sequences and billing, the patterns a human reviewer misses.
- **Transformer models** reading the narrative descriptions in claims for inconsistencies and suspicious language.

He cites a 23% improvement in detection accuracy for this combination compared with earlier methods. The point is less any single model than combining evidence from documents, histories and text on the same claim.

## Streaming is what makes it prevention

The architectural shift is the SRE-relevant part. With stream processing on Kafka and Flink, claims are screened as they arrive instead of in a nightly batch, and alerts fire before the payment is released. That turns fraud work from recovery into intervention, and it lets investigators spend their time on the high-risk queue rather than on every claim.

It also means the scoring path is now on the critical path for payments. A slow or broken model stalls legitimate claims, which is exactly the kind of dependency that needs SLOs, monitoring and a fallback.

## Federated learning for data you cannot share

The most interesting idea is cross-jurisdiction collaboration. Insurers, agencies and regulators each hold part of the picture but cannot pool raw claims data. Federated learning lets each party train locally and share only model updates. Sasidhar reports this reaching 85 to 90% of centralised detection accuracy while keeping sensitive data where it lives. Fraud rings that span regions show up without anyone violating privacy law.

He reports pilot results of a 50% drop in fraudulent payouts and a 70% reduction in manual review, plus fewer false positives, which means fewer delays for honest claimants.

## Explainability is a regulatory requirement

The closing section is a reminder that a fraud model has an audience beyond engineers. Decisions must be justifiable to regulators and policyholders, which means documented training data and decision factors, privacy compliance, regular bias audits, and human review of algorithmic decisions. His rollout advice is incremental: assess current vulnerabilities and data readiness, pilot on high-risk claim categories, then scale claim type by claim type.

## Who should watch

Engineers and data teams in insurance or payments who are moving from batch rules to real-time scoring, and anyone who needs a short tour of federated learning in a regulated setting. It is an overview rather than an implementation walkthrough, so do not expect Flink job configs.

## Related Conf42 talks

- [Pravesh Nikhare on AI-powered dental claims processing and fraud detection](https://www.conf42.com/Large_Language_Models_LLMs_2025_Pravesh_Nikhare_dental_claims_fraud) at Conf42 LLMs 2025, another insurance claims pipeline.
- [Venkateswarlu Boggavarapu on graph databases for financial fraud detection](https://www.conf42.com/Machine_Learning_2025_Venkateswarlu_Boggavarapu_fraud_detection_db_graph) at Conf42 Machine Learning 2025, for the organised-ring angle.

[Watch Sasidhar Reddy Somula's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Sasidhar_Reddy_Somula_real_time_fraud), part of [Conf42 SRE 2025](https://www.conf42.com/sre2025).

[Watch the talk on YouTube](https://youtu.be/IxNdPmSBDYc).

## Watch the talk

[Real-Time Fraud Prevention at Scale: SRE + Advanced ML for MCCA Reimbursement Protection ​​](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Sasidhar_Reddy_Somula_real_time_fraud) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

# Fraud detection moved from overnight batches to milliseconds

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/python2025/cloud-fraud-detection-in-milliseconds

In short: Narendra Bhargav Boggarapu of Wells Fargo at Conf42 Python 2025 on cloud ML fraud detection, false positives and a 1.5M transactions/second case study.

A fraud check that runs in tomorrow's batch is a fraud check the fraudster has already beaten. At Conf42 Python 2025, Narendra Bhargav Boggarapu, Lead Software Engineer at Wells Fargo, explains how cloud-based machine learning moved fraud detection from rule-based batch jobs to scoring transactions in tens of milliseconds, and why cutting false positives matters as much as catching fraud.

What the talk is and isn't: the abstract promises the Python internals (FastAPI, Ray, MLflow), but the recording stays at the architecture and business-outcome level. There is no code and those frameworks don't come up. Watch it for the shape of the problem and the case study, not for an implementation.

## Rules and batches leave a window open

Boggarapu starts with the legacy picture. Traditional systems ran on hand-written rules and processed transactions in batches, taking anywhere from 30 minutes to hours to flag something, longer at peak. He puts their accuracy as low as 50% in some cases, with a high false positive rate. That delay is the vulnerability: the window between a transaction and its review is where fraud happens.

## Speed comes from real-time scoring, not just bigger batches

The modern version aggregates data in real time from transaction logs, customer history and external threat intelligence, then lets ML models find patterns that rules miss. The numbers he gives are 20 to 50 milliseconds per transaction using parallel processing, fast enough to block a payment before it completes, with detection accuracy above 90% and the ability to adapt to new fraud patterns without someone rewriting rules.

## False positives are a customer experience bug

The section most engineers will nod along to is about false alarms. Every legitimate card payment that gets declined is a support call and possibly a lost customer. Boggarapu reports that their system cut false fraud alerts by more than 70%, and frames it as the second half of the job: accuracy without precision just moves the pain from the fraud team to the customers.

## The 1.5M transactions per second case study

The centrepiece is a Fortune 100 credit card provider processing more than 1.5 million transactions per second, which he compares to more than the New York Stock Exchange, and handling holiday peaks without degradation. Moving to the cloud-based system brought what he describes as a 71% reduction in fraud losses. The talk doesn't go into how the system is partitioned or deployed, which is the part we'd have liked more of.

## Security, audits and a 30-day pilot

The rest covers the controls around the models: AES-256 encryption at rest and in transit, layered defences with intrusion detection and biometric access control, monthly penetration tests and quarterly third-party audits for SOC 2 Type 2 and ISO 27001. His practical next steps are sensible: evaluate platforms on detection accuracy, processing speed and integration; start with a 30-day pilot to tune before full rollout; put a data governance framework in place; and share threat intelligence across institutions, because fraud rings don't stop at one bank.

## Who should watch

Engineers and product people new to payments fraud who want the problem framed end to end, and anyone building the business case for moving a rules engine to ML. If you need the Python architecture the abstract describes, the related talks below get more specific.

## Related Conf42 talks

- [Venkateswarlu Boggavarapu on financial fraud detection with graph databases](https://www.conf42.com/Machine_Learning_2025_Venkateswarlu_Boggavarapu_fraud_detection_db_graph) (Conf42 Machine Learning 2025)
- [Sandeep Katuri on AI-powered fraud detection in cloud-native digital payments](https://www.conf42.com/Cloud_Native_2025_Sandeep_Katuri_fraud_detection_digital_payments_security) (Conf42 Cloud Native 2025)
- [Satyanandam Kotha on real-time fraud detection for e-commerce review manipulation](https://www.conf42.com/Machine_Learning_2025_Satyanandam_Kotha_fraud_architecture_detection) (Conf42 Machine Learning 2025)

[Watch Narendra Bhargav Boggarapu's talk](https://www.conf42.com/Python_2025_Narendra_Bhargav_Boggarapu_fraud_python_transactions)

[Watch the talk on YouTube](https://youtu.be/21_u_XDBnTo).

## Watch the talk

[High-Performance Fraud Detection with Python: Architecting a Cloud-Native Solution for 1.5M Transactions per Second](https://www.conf42.com/Python_2025_Narendra_Bhargav_Boggarapu_fraud_python_transactions) at Conf42 Python 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

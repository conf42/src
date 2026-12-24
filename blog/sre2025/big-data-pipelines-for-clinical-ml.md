# Clinical ML lives or dies on messy, unstructured data

Conf42 Blog, 2026-12-01. https://www.conf42.com/blog/sre2025/big-data-pipelines-for-clinical-ml

In short: Arun Vivek Supramanian of Amazon at Conf42 SRE 2025 on the data lakes, ETL and ML models behind diagnostics, imaging and clinical NLP in healthcare.

Most healthcare data is images, notes and sensor streams, and the hard part of clinical machine learning is getting that into a shape a model can use. At Conf42 Site Reliability Engineering 2025, Arun Vivek Supramanian, Senior Data Engineer at Amazon, walked through the data sources, processing frameworks and model families behind ML in healthcare, and the security and workflow problems that decide whether any of it reaches a clinician.

It is a compact survey aimed at engineers who know data platforms and want to see where healthcare differs.

## The data is big, varied and dirty

Arun's starting point: around 80% of healthcare data is unstructured, from imaging to clinical notes to wearable streams. He breaks down the sources. EHRs hold history, medications, labs and physician notes. Imaging makes up most of the volume, with a single radiology department generating up to a hundred thousand images a day. Each sequenced genome adds 200-plus GB. Wearables collect 10 to 20 biometric points per second.

Then the three problems. Heterogeneity: structured tables, free text, time series and images in the same patient record, so SQL alone will not cut it. Volume and velocity: he puts a 300-bed hospital at 50 TB a year from EHRs and an ICU monitor at 2,000-plus readings per second. Quality: smoking status missing in 60% of records, diagnosis codes varying between hospitals.

## Schema on read, because the schema keeps changing

The infrastructure section makes the case for frameworks that tolerate this mess. Apache Spark for in-memory batch and stream processing, with one provider cutting clinical model training time by 88% after moving off disk-based processing. Hadoop for semi-structured and unstructured data, used by a public health network to integrate radiology scans and clinical notes from more than ten hospitals.

Cloud data lakes are the main recommendation, because traditional warehouses force early schema decisions while healthcare data types keep shifting. One US network combined imaging, EHR and telemetry in a lake and got pipelines that took days down to around an hour.

## ETL that preserves clinical meaning

His best line of thought is that healthcare ETL is about meaning, not just movement. Extraction is followed by normalisation to clinical vocabularies such as SNOMED CT, LOINC and RxNorm, validation to catch missing and inconsistent entries, transformation for model readiness, and incremental loading for streaming data. One hospital cut pipeline latency from 2.5 days to 11 hours, enough for near real-time use in critical care.

## The models on top

With the data in place, the model examples cover familiar ground. A deep learning model for 30-day readmission reached an AUC of 0.87. LSTM networks on ICU time series flagged deterioration six to ten hours earlier than manual methods. CNNs for lung nodule detection performed comparably to expert radiologists, and segmentation architectures cut manual processing time by 60%. NLP extracts structure from discharge summaries and pathology reports and automates clinical trial matching.

## Trust is a deployment requirement

The closing section is the reality check. Security failures often come from access control misconfiguration, so HIPAA-grade protection means encryption, role-based access and audit logs. Clinicians already spend hours in EHRs, so any tool must live inside existing workflows. And if a model influences care, you must be able to explain why, which means explainable AI and clear accountability.

## Who should watch

Data engineers and SREs starting on healthcare platforms who want the map before the details. Experienced healthcare ML practitioners will know most of the examples; the ETL-for-meaning section is the part worth passing to a new team member.

## Related Conf42 talks

- [Kamal Gupta of Amazon on high-performance healthcare ML systems in Go](https://www.conf42.com/Golang_2025_Kamal_Gupta_healthcare_ml) at Conf42 Golang 2025.
- [Yogesh Seenichamy on machine learning in healthcare](https://www.conf42.com/Machine_Learning_2023_Yogesh_Seenichamy_ml_healthcare) at Conf42 Machine Learning 2023, an earlier introduction.

[Watch Arun Vivek Supramanian's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Arun_Vivek_Supramanian_revolutionizing_healthcare_big), part of [Conf42 SRE 2025](https://www.conf42.com/sre2025).

[Watch the talk on YouTube](https://youtu.be/R_nV0otZXWw).

## Watch the talk

[Revolutionizing Healthcare with Big Data and Machine Learning: Transforming Patient Care](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Arun_Vivek_Supramanian_revolutionizing_healthcare_big) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

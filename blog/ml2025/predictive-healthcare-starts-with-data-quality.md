# Predicting cardiac events early starts with boring data quality

Conf42 Blog, 2026-11-30. https://www.conf42.com/blog/ml2025/predictive-healthcare-starts-with-data-quality

In short: Darshan Patel explains at Conf42 Machine Learning 2025 the data pipeline and explainability work behind predictive healthcare AI.

What if a model could flag a heart attack days before it happens? That question opens Darshan Patel's talk at Conf42 Machine Learning 2025. Patel, a data engineer specialising in healthcare data compliance and analytics, spends most of it on the unglamorous answer: predictive healthcare works only when the data pipeline underneath it is clean, harmonised and fast, and when clinicians can see why the model raised an alert.

## Healthcare collected the data, then mostly ignored it

Patel frames the field in three phases. Traditional care was reactive and largely on paper. The digital phase, driven by electronic health records from the 2000s, captured vitals, labs, medications and notes, but most of that data went no further than billing and record keeping. The current phase uses machine learning on the same data to predict risk, sometimes days or weeks ahead, increasingly with signals from consumer devices like the Apple Watch.

He cites research showing a 70% improvement in early cardiovascular risk detection, roughly a week or more of advance warning, and about a one-third reduction in emergency room visits from interventions based on those alerts.

## The pipeline has four stages and the model is the third

His integration architecture runs:

1. **Source integration**: EHRs, wearables, genetic testing, lab information systems and image archives.
2. **Harmonisation**: aligning units, terminologies and formats. One hospital reports glucose in one unit, another in a different one; diagnosis codes vary between ICD and SNOMED.
3. **AI processing**: models trained on the unified data.
4. **Clinical insight delivery**: alerts inside the EHR, dashboards or mobile apps, so the prediction reaches someone who can act on it.

The fourth stage is the one projects forget. A correct prediction that lands in a dashboard nobody opens is the same as no prediction.

## A missing decimal point is a clinical risk

The data quality section is the strongest part of the talk. Patel's framework has four steps: cleansing (typos, unit errors, duplicate records), normalisation (unit conversion, terminology mapping, consistent timestamps), integration (linking a patient's lab results, medications and wearable data into one profile) and validation (statistical checks, logic rules and clinical review). His examples are memorable: a temperature of 103.0 Fahrenheit losing its decimal point, or a male patient listed as pregnant. In most domains, bad data gives you a bad dashboard. In healthcare it can give you an unsafe recommendation.

He lists four technical challenges up front as well: privacy and HIPAA compliance (with de-identification, masking and federated learning as tools), interoperability across Epic, Cerner and proprietary device formats, latency (a sepsis alert that arrives 20 minutes late may be useless), and data quality.

## Explainability is what gets the model used

On modelling, Patel recommends ensembles for structured EHR data, deep learning for imaging, and probabilistic models where uncertainty has to be expressed, with version control so clinical audits can trace which model made which call. Then comes the adoption problem: if a clinician does not trust an output, it will not be used. His four techniques are feature attribution (show that rising white blood cell count drove the sepsis flag), visual dashboards with trend lines and confidence bars, contextual explanations tied to medical knowledge, and confidence metrics so a 95% prediction is treated differently from a 60% one.

He closes with a regional hospital case where cardiac readmissions fell by about a third after the model was embedded in the EHR and staff were trained on reading its alerts.

## Who should watch

Data engineers moving into healthcare, and ML teams whose models work in notebooks but stall at clinical adoption. It is a broad overview rather than a technical walkthrough of one model, and the explainability section is the part worth stealing for any regulated domain.

## Related Conf42 talks

- Santhosh Kumar Rai on [cloud-native data engineering for precision medicine](https://www.conf42.com/Cloud_Native_2025_Santhosh_Kumar_Rai_data_engineering_healthcare_precision).
- Kamal Gupta on [building healthcare ML systems with Go](https://www.conf42.com/Golang_2025_Kamal_Gupta_healthcare_ml), from development to deployment.
- Yogesh Seenichamy on [machine learning in healthcare](https://www.conf42.com/Machine_Learning_2023_Yogesh_Seenichamy_ml_healthcare) at an earlier edition of the same conference.

[Watch Darshan Patel's talk](https://www.conf42.com/Machine_Learning_2025_Darshan_Patel_diagnosis_predictive_healthcare)

[Watch the talk on YouTube](https://youtu.be/lJxnRw4T8pY).

## Watch the talk

[From Data to Diagnosis: Engineering AI-Powered Predictive Healthcare Systems](https://www.conf42.com/Machine_Learning_2025_Darshan_Patel_diagnosis_predictive_healthcare) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

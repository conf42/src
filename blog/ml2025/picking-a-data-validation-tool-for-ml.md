# Great Expectations, Deequ or TFDV, picking a data validator for ML

Conf42 Blog, 2026-11-29. https://www.conf42.com/blog/ml2025/picking-a-data-validation-tool-for-ml

In short: Sunil Kumar Mudusu of Church Mutual at Conf42 Machine Learning 2025 compares three open-source data validation tools for ML pipelines.

Bad data doesn't crash your model; it quietly makes it worse, and you find out from a business user. Sunil Kumar Mudusu, Lead AI Engineer and Data Engineer at Church Mutual Insurance Company, gave a short, practical talk at Conf42 Machine Learning 2025 comparing three open-source tools that catch those problems before training: Great Expectations, Amazon's Deequ and TensorFlow Data Validation.

It is a brisk introduction rather than a hands-on workshop, and that is its strength: in a few minutes you get a decision rule for which validator fits your stack.

## The problems you are guarding against

Mudusu lists the usual suspects: missing values, numbers stored as text, formats that change over time, extreme or strange values, and duplicate rows. The abstract adds the two that hurt ML the most: schema drift and unexpected distributions. Any of them can survive a pipeline run without an error and still degrade predictions. His point is simple: don't spend all your effort on the model and none on what feeds it, and make the checks automatic.

## Three tools, three sweet spots

**Great Expectations** is the Python-first option. You declare rules about what your data should look like, it runs against pandas, SQL and Spark, and it produces readable reports. Mudusu recommends it for Python teams and small to medium datasets, and warns that it is not ideal for very large or real-time data.

**Deequ** comes from Amazon and runs on Apache Spark. It is built for big, frequently changing datasets and can track data quality metrics over time. It suits AWS users and Spark teams, and is overkill for small projects or beginners.

**TensorFlow Data Validation** is his favourite. It is part of the TensorFlow ecosystem, profiles datasets before training and detects anomalies automatically. It fits TensorFlow and production ML pipelines well, and is less useful if you train with something else.

## The decision rule

His summary is easy to remember: Great Expectations for flexible rules and clear reports, Deequ when data is big or always changing, TFDV when you are on TensorFlow. The abstract frames the same choice by workload: batch pipelines, streaming systems or end-to-end ML platforms. Check early, check often, and pick the tool that matches the team rather than the one with the most stars.

What the talk doesn't cover is equally worth knowing: there's no live demo and no configuration walkthrough, so plan to read each tool's docs after watching. Think of it as the five-minute briefing before you open three browser tabs.

## Who should watch

Data and ML engineers adding validation to a pipeline for the first time, and leads who need to justify one tool over another. Teams already running one of these in production will find little new.

## Related Conf42 talks

- Saiteja Jonnalagadda (CVS Health) on [engineering data quality into MLOps at healthcare scale](https://www.conf42.com/MLOps_2026_Saiteja_Jonnalagadda_healthcare_quality_data).
- Shashank Reddy Beeravelly (Walmart) on [AI-driven data quality management with Python](https://www.conf42.com/Python_2025_Shashank_Reddy_Beeravelly_data_quality_management).
- Rahul Ameria (Meta Platforms) on [Kubernetes orchestration for enterprise data quality](https://www.conf42.com/Kube_Native_2025_Rahul_Ameria_mdm_quality_orchestration).

[Watch Sunil Kumar Mudusu's talk](https://www.conf42.com/Machine_Learning_2025_Sunil_Kumar_Mudusu_data_quality_validation)

[Watch the talk on YouTube](https://youtu.be/4fNHeQWpRYg).

## Watch the talk

[Data Quality and Validation in ML Pipelines](https://www.conf42.com/Machine_Learning_2025_Sunil_Kumar_Mudusu_data_quality_validation) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

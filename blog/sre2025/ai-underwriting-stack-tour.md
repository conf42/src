# A tour of the AI underwriting stack, from random forests to SharePoint

Conf42 Blog, 2026-12-01. https://www.conf42.com/blog/sre2025/ai-underwriting-stack-tour

In short: Harsha Vardhan Reddy Yeddula at Conf42 SRE 2025 maps the ML, NLP and computer vision models behind AI insurance underwriting and where each one fits.

Underwriting is a document problem wearing a risk-model costume. At Conf42 Site Reliability Engineering (SRE) 2025, Harsha Vardhan Reddy Yeddula, who lists Osmania University Hyderabad and says he has more than ten years in insurance IT, gave a model-by-model tour of how AI is being wired into insurance underwriting, from classic classifiers to NLP on policy documents, computer vision on property photos, and Copilot inside SharePoint.

If you want a single map of which technique sits where in an underwriting pipeline, this is it. It is a survey, dense with figures, and it moves fast.

## Pick the model by what the regulator will ask

The first section compares three classic machine learning models for risk classification: random forests, logistic regression and gradient boosting. The comparison that matters is not raw accuracy. Yeddula singles out logistic regression for its complete algorithm transparency for regulatory compliance, even though the boosted models score higher in his figures.

That is the right framing for anyone building in a regulated domain. The model you can explain to an auditor often beats the one that wins the leaderboard, and a pipeline can use both: the transparent model for decisions that need justifying, the stronger one for triage.

## Most of the work is reading

The NLP section is where underwriting actually lives. Policies, riders and endorsements are long documents, and the talk describes BERT-based models, named entity recognition and coverage-gap detection pulling key facts out of them. The headline contrast is a standard policy analysed in seconds versus close to an hour by hand.

He also covers predictive models for fraud: time series for predicting claims, graph neural networks for fraud rings, and autoencoders for spotting claim patterns that no rule describes. The graph and autoencoder pieces are the ones worth noting if you build anomaly detection elsewhere; the techniques transfer directly to ops data.

## Computer vision for property, and the renewal nobody thinks about

Property assessment gets its own section. Image capture feeds detectors (he names YOLO and Faster R-CNN variants) that identify property features and structural damage, cutting inspection time from close to an hour per property to a few minutes in his numbers.

The underrated bit is policy renewal. Every policy comes up for renewal on a cycle, and robotic process automation plus models turn a manual, hours-long renewal review into minutes per policy. Renewals are boring, high volume and rule-heavy, which is exactly why they are a good first target.

## The SharePoint ending

The talk closes somewhere unexpected: Microsoft SharePoint and Copilot. Yeddula's argument is that insurance is all about content, metadata and file repositories, so the collaboration layer is where AI shows up for underwriters day to day, through summarisation, AI-assisted authoring, automatic content classification and SharePoint agents. It is clearly where his own consulting experience sits, and he offers help with moving content to the cloud.

## A note on the numbers

Almost every slide carries percentages for accuracy, speed and cost. They are not tied to a named carrier or study in the talk, so use them as rough orders of magnitude, not as targets for your own project.

## Who should watch

Engineers and architects new to insurance who want the vocabulary: which model for risk scoring, which for documents, which for images. Teams on Microsoft 365 wondering where Copilot fits in an underwriting workflow. If you want implementation detail or failure stories, this survey will leave you wanting more.

## Related Conf42 talks

- [AI-Driven Insurance Operations: MLOps Strategies](https://www.conf42.com/MLOps_2025_Sameer_Joshi_ai_driven_insurance) by Sameer Joshi covers running these models in production.
- [From Manual to Magical: How Rule-Based AI is Transforming Dental Insurance Claims](https://www.conf42.com/Cloud_Native_2025_Pravesh_Nikhare_insurance_rules_processing) by Pravesh Nikhare makes the case for rules next to models.
- [AI-Powered Fraud Detection in Cloud-Native Financial Systems](https://www.conf42.com/Cloud_Native_2025_Sandeep_Jarugula_fraud_detection_analytics_security) by Sandeep Jarugula goes deeper on behavioural fraud analytics.

[Watch Harsha Vardhan Reddy Yeddula's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Harsha_Vardhan_Reddy_Yeddula_harnessing_ai_next)

[Watch the talk on YouTube](https://youtu.be/Cx3nH_oc5hE).

## Watch the talk

[Harnessing AI for Next-Gen Underwriting in Insurance: Boosting Efficiency, Precision, and Innovation](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Harsha_Vardhan_Reddy_Yeddula_harnessing_ai_next) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

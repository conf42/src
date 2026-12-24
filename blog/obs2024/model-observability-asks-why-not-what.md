# Model monitoring tells you the accuracy dropped; observability asks why

Conf42 Blog, 2026-12-13. https://www.conf42.com/blog/obs2024/model-observability-asks-why-not-what

In short: Omotayo Alimi (Ceedees Investments) at Conf42 Observability 2024 on observing ML, LLM and vision models - drift, hallucinations, SHAP and Grad-CAM

A model that passed every offline test can still embarrass you in production, and the dashboard showing its accuracy won't say why. At Conf42 Observability 2024, Omotayo Alimi, Senior Software Engineer at Ceedees Investments, surveys model observability across three families of systems, classic ML, large language models and computer vision, and lays out what goes wrong in each and which techniques tell you why.

It is a survey talk: broad, well organized, light on war stories. Think of it as a checklist you can hold your own ML platform against.

## How is model observability different from model monitoring?

Omotayo draws the line clearly. Monitoring collects metrics over time, detects anomalies and trends, checks the model stays within thresholds and focuses on system health. Observability gives real-time insight, diagnoses issues inside the process, reveals the dependencies underneath and explains why the anomaly happened. On root-cause analysis he said at Conf42 Observability 2024: "It helps engineers to go down into the root cause and helps them understand the specifics behind any specific issue."

His cautionary tale is Bard's launch campaign, which claimed the James Webb Space Telescope took the first ever image of an exoplanet. It didn't, and in his words "Google reportedly lost $100 billion in market value because of this blunder." The point is that users often can't tell when a model is wrong, so somebody upstream has to.

The building blocks he lists are event logging, tracing data through each stage, model profiling, bias detection and anomaly identification.

## What breaks in classic ML?

Three things, mostly. Data drift: the statistical properties of the data move away from the training set, as covariate shift (input distributions change) or model drift (the relationship between inputs and target changes), driven by customer behavior, the external environment, demographics or your own product updates. Performance degradation as usage grows, from overfitting, outliers, adversarial attacks or shifting patterns. And data quality: missing data, labeling errors, disparate sources, privacy constraints, inconsistent formats and samples that don't represent reality.

The metrics are the familiar ones: precision, recall, F1, AUC ROC and MAE. For explaining decisions he covers SHAP, which computes the Shapley value of each feature for global and local importance, and LIME, which perturbs inputs and trains a simpler model on the results to estimate which features mattered.

## Why are LLMs harder to observe?

Because there is often no single right answer. Omotayo's list of LLM-specific problems: hallucinations, no single ground truth, answers that are correct but irrelevant or badly toned, jailbreaks that slip past safety, and the cost of retraining to keep answers current.

The evaluation toolkit he proposes is user feedback on bias and misinformation, embedding visualization to compare prompt and response embeddings for relevance, prompt testing, checking that retrieval systems fetch from the right sources, and fine-tuning on domain data instead of full retraining. Automated scores include BLEU, ROUGE, METEOR and CIDEr, alongside human feedback, custom metrics and RLHF. For explanation, attention-based techniques show which tokens a transformer weighted most, and saliency methods compute gradients against the input or mask features to see what changes.

## And computer vision?

Images drift too: lighting and backgrounds change. Occlusion hides the object you care about and causes misclassification, labeled training images are scarce, and some use cases, medical diagnosis and self-driving cars among them, make every error expensive. The remedies are image-quality and performance metrics, domain experts in the labeling loop, real-time monitoring of cameras and sensors at the edge, label reviews, and fine-tuning when the data diverges. Metrics: mAP, IoU and panoptic quality. For explanation, he compares Integrated Gradients, XRAI (which scores regions rather than single pixels) and Grad-CAM's heatmaps.

He closes with where the field is heading: explanations ordinary users can read, explainable AI used to spot bias, explainability methods borrowing from psychology and philosophy, and causal AI.

## Who should watch

Software and platform engineers who have inherited models in production and need a vocabulary for what to measure. ML specialists will know most of it, but the side-by-side of classic ML, LLM and vision failure modes is a handy reference.

## Related Conf42 talks

- Satyanand Kale and Gayathri Shivaraj on [LLMs at Amazon scale](https://www.conf42.com/Observability_2024_Satyanand_Kale_Gayathri_Shivaraj_leveraging_large_language) at the same event.
- Shreya Gupta on [scalability and efficiency in ML](https://www.conf42.com/Observability_2025_Shreya_Gupta_scalability_efficiency_ml) at Conf42 Observability 2025.
- Jyotheeswara Reddy Gottam on [metrics for testing AI](https://www.conf42.com/Observability_2025_Jyotheeswara_Reddy_Gottam_ai_metrics_testing).

[Watch Omotayo Alimi's talk](https://www.conf42.com/Observability_2024_Omotayo_Alimi_machine_frontier_systems)

[Watch the talk on YouTube](https://youtu.be/TA9Vh7Ug3vw).

## Watch the talk

[The Next Frontier: Observability in Machine Learning Systems](https://www.conf42.com/Observability_2024_Omotayo_Alimi_machine_frontier_systems) at Conf42 Observability 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

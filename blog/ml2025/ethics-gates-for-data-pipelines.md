# Fairness belongs in the data pipeline, not the model review

Conf42 Blog, 2026-11-29. https://www.conf42.com/blog/ml2025/ethics-gates-for-data-pipelines

In short: Amazon's Arun Vivek Supramanian at Conf42 Machine Learning 2025 on privacy, bias and four ethics gates built into data pipelines.

"I just build the pipeline" stops being a defence once the pipeline feeds a model that decides who gets a loan. At Conf42 Machine Learning 2025, Arun Vivek Supramanian, Senior Data Engineer at Amazon, argued that privacy and fairness are data engineering problems first, and that the place to enforce them is a set of gates inside the pipeline rather than a one-off audit at the end.

## Bias is in the data before it is in the model

Supramanian's examples are the familiar ones, told from the plumbing side. Cambridge Analytica, in his framing, was a breakdown of governance and consent before it was a model failure. The resume-screening model that penalised applications mentioning "women's" learned it from historical hiring data. A chatbot trained on internal company data leaked social security numbers when prompted cleverly. The common thread: nobody upstream asked what the data carried.

His point is that bias can enter at collection, preprocessing and labelling, so treating fairness as a property of the trained model is checking the wrong layer.

## Noise with a budget

On privacy, the talk sticks to two techniques with real deployments behind them. Differential privacy adds calibrated noise so aggregates survive while individuals don't: Supramanian cites Apple collecting phone usage statistics with epsilon values between two and four, and Google using values as low as 0.3. K-anonymity makes each record indistinguishable from at least k-1 others. His recommendation is to combine them, since anonymisation alone has a long history of being undone by a clever join.

## Two case studies with before and after

The e-commerce case: a recommendation engine served women suggestions 18% less aligned with their preferences, because training data skewed toward male purchase behaviour. Stratified sampling, fairness-aware feature engineering and retraining narrowed the gap and lifted satisfaction scores overall.

The healthcare case is the stronger one. A readmission model underperformed for non-white patients because they were underrepresented. The team redesigned collection with targeted outreach, raising non-white representation from 24.7% to 49%, used federated learning across five institutions, and generated synthetic records with GANs for rare subgroups. Performance disparity dropped by 68%. Supramanian's line is that this is fairer and clinically better at the same time.

He also flags intersectional testing: a credit model can look fair by gender and by race separately and still disadvantage Black women. He cites that only 29% of organisations test for this.

## Four gates and a paper trail

The practical core is an ethics-by-design model with four checkpoints: a collection gate (consent, representation), a processing gate (does a transformation introduce bias), an output gate (are results privacy-safe and fair) and a monitoring gate (new risks after deployment). Around that sits documentation that goes past lineage to record trade-offs, discovered biases and known limitations, such as a dataset that excludes under-18s. Toolkits like IBM's AI Fairness 360 help, but he is clear they are not silver bullets and need validating in production, not only in test suites.

## Who should watch

Data engineers who own pipelines feeding ML, and anyone facing GDPR, HIPAA or the EU AI Act questions about where fairness checks live. It is a concise overview rather than a code walkthrough, so bring your own implementation details.

## Related Conf42 talks

- Pratik Thantharate on [the privacy risks of data-hungry language models](https://www.conf42.com/Machine_Learning_2024_Pratik_Thantharate_privacy_predicament_datahungry).
- Natalia Grybovska (Meta) on [building privacy-aware infrastructure](https://www.conf42.com/Platform_Engineering_2024_Natalia_Grybovska_privacy_aware_infrastructure).
- Neelima Verma on [why a compliant ML model can still cause harm](https://www.conf42.com/MLOps_2026_Neelima_Verma_fairness_compliant_harm).

[Watch Arun Vivek Supramanian's talk](https://www.conf42.com/Machine_Learning_2025_Arun_Vivek_Supramanian_privacy_engineering_ethical)

[Watch the talk on YouTube](https://youtu.be/tUzMbLTo-bk).

## Watch the talk

[Ethical Data Engineering: Addressing Privacy, Bias, and Fairness in AI Systems](https://www.conf42.com/Machine_Learning_2025_Arun_Vivek_Supramanian_privacy_engineering_ethical) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

# Make the platform cloud-native before you add the ML

Conf42 Blog, 2026-11-29. https://www.conf42.com/blog/ml2025/ml-needs-a-cloud-native-base-first

In short: Tejaswi Katta of Logicgate Technologies at Conf42 Machine Learning 2025 on embedding ML into microservices, containers and serverless architectures.

Bolting a model onto a monolith gets you a demo; embedding it in a cloud-native platform gets you a system that learns. At Conf42 Machine Learning 2025, Tejaswi Katta of Logicgate Technologies, who has spent about 15 years in enterprise integration and AI, made the case for ML as the catalyst of cloud-native transformation, and one of his four closing priorities is the one most teams skip: get the platform genuinely cloud-native before layering ML on top.

It's a brisk, high-level talk that works as a map of the territory more than a build guide.

## Four steps of cloud architecture

Katta's evolution story has four stages. Monolithic applications were static, tightly coupled and hard to scale. Lift-and-shift migration improved resource utilisation but changed little architecturally. Cloud-native design broke systems into microservices and containers under orchestration, adding resilience and flexibility. The fourth stage embeds ML into that architecture, so the system predicts and automates decisions instead of just running them.

## What distributed computing buys ML

Running ML in a cloud-native environment lets you lean on distributed computing. He cites 10 to 20 times faster training through parallelised pipelines, elastic scaling that matches resources to demand, routine petabyte-scale processing and pay-for-what-you-use economics. On the operations side, ML-driven automation adds predictive scaling ahead of spikes, continuous self-optimisation of parameters and automated threat detection; he reports organisations seeing 45 to 60% less downtime and 30 to 40% better resource efficiency.

For hybrid and multi-cloud estates his checklist is short and sensible: centralised governance for model management and security policies, edge deployment for latency-sensitive inference, provider choice based on accelerators or pricing, and failover so predictions keep flowing when a region goes down.

## The hard parts, named plainly

The challenges slide is the most useful one for practitioners:

- **Model drift** as real-world data changes, which means continuous monitoring and retraining.
- **Black-box models** that make interpretability and audit difficult.
- **Data quality** across distributed services, a perennial struggle.
- **New attack surfaces**: adversarial attacks, model poisoning and privacy leaks.

His emerging answers map one to one: MLOps platforms that automate the lifecycle from data prep to deployment (he cites deployment times cut by almost 80%), explainability frameworks such as SHAP and LIME for trust and compliance, and federated learning to train on decentralised data without moving it.

## A four-step plan

The implementation framework is assessment (align ML initiatives with business priorities), architecture design (microservices, data pipelines, governance), a focused proof of concept that demonstrates return on investment, then scaling the successful patterns enterprise-wide. On impact he reports features reaching market 65% faster and leaders growing 20 to 30% faster than peers on conventional architectures, while noting the revenue percentages look modest and the absolute gains don't.

His closing priorities: tie every ML initiative to clear business metrics, make sure the platform really is cloud-native (containers, microservices, infrastructure as code), invest in DataOps and MLOps, and build cross-functional squads that combine data science, cloud engineering and domain knowledge.

## Who should watch

Engineering leaders sequencing a modernisation programme, and architects who need a crisp slide on why ML on a shaky platform is a bad idea. Practitioners already running MLOps pipelines will recognise most of it; the drift and security list is still a good review.

## Related Conf42 talks

- Tomas Fernandez on [MLOps from Jupyter to production](https://www.conf42.com/Machine_Learning_2024_Tomas_Fernandez_mlops_jupyter_production).
- Mohan Singh on [autonomous MLOps with self-healing infrastructure](https://www.conf42.com/MLOps_2025_Mohan_Singh_building_autonomous_mlops).
- Bharath Reddy Baddam on [bridging the gap from AI research to production systems](https://www.conf42.com/MLOps_2025_Bharath_Reddy_Baddam_bridging_mlops_gap).

[Watch Tejaswi Katta's talk](https://www.conf42.com/Machine_Learning_2025_Tejaswi_Katta_transformation_digital_cloudnative)

[Watch the talk on YouTube](https://youtu.be/FQAQfx8effs).

## Watch the talk

[Machine Learning as a Catalyst for Cloud-Native Digital Transformation](https://www.conf42.com/Machine_Learning_2025_Tejaswi_Katta_transformation_digital_cloudnative) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

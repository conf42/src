# Intelligent platforms start with governance, not models

Conf42 Blog, 2026-11-29. https://www.conf42.com/blog/ml2025/ml-turns-cloud-platforms-into-business-drivers

In short: Walmart's Baba Prasad Pendyala at Conf42 Machine Learning 2025 on turning cloud infrastructure into ML-driven platforms that predict and self-heal.

Cloud gave us elastic infrastructure; machine learning is supposed to make it think. At Conf42 Machine Learning 2025, Baba Prasad Pendyala, Staff Technical Program Manager for infrastructure engineering and CI/CD at Walmart, argued that the next step after migration is a platform that predicts, optimises and heals itself, and that the work that makes or breaks it is governance and organisational readiness rather than the model.

This is a strategy talk aimed at the people who fund and run platform teams. There's no code on screen. What you get is a map of the journey and a checklist of where these programmes tend to stall.

## Three eras of infrastructure

Pendyala frames the story in three steps. Traditional infrastructure meant manual provisioning, fixed capacity and reactive management. Cloud migration brought elasticity and automation. The third step is ML integration: systems that forecast load, tune themselves and recover without a human in the loop. He lingers on self-healing because, in his view, it's what enterprise buyers ask for now.

That shift, he says, needs a different kind of architect, one who can align ML with business goals, build models that suit cloud environments and still knows the infrastructure underneath. Infrastructure mastery is the foundation in his list, not an afterthought.

## The toolbox is ordinary on purpose

The frameworks he names are the familiar ones: TensorFlow scaling training across distributed infrastructure, Kubeflow orchestrating ML workflows on Kubernetes, MLOps platforms covering the lifecycle from development to monitoring, and managed cloud ML APIs for vision, language and prediction. The point isn't novelty. It's that these pieces already exist, so the hard part has moved elsewhere.

## Governance comes before scale

"Innovation without governance invites chaos" is the line that carries the middle of the talk. His governance loop has four parts: define architectural standards for ML across the enterprise, enforce compliance with security, regulatory and ethical-AI requirements, measure outcomes against business objectives, and feed those outcomes back into the standards.

He then maps learning styles to infrastructure jobs. Supervised learning handles anomaly detection and capacity forecasting from labelled history. Unsupervised learning finds clusters and correlations in telemetry nobody thought to label. Reinforcement learning drives auto-scaling, network tuning and adaptive security response, the self-healing part. His summary: humans guide machines, machines learn from operations.

## A healthcare case and the numbers behind it

The concrete example is a healthcare provider with a 30% readmission rate and 65% diagnostic accuracy. Cloud ML models wired into the existing EHR systems analysed vitals, labs, medication data and social determinants of health to flag deterioration risk early. Pendyala reports readmissions down 47%, accuracy up to 92% and savings above $3 million a year. He also cites cross-enterprise figures such as 31% lower cloud costs and 67% faster issue resolution. The talk doesn't detail the methodology behind them, so treat them as the speaker's benchmarks rather than a study.

## Where it breaks

The most useful slide for practitioners is the list of failure modes: data quality (garbage in, garbage out), legacy integration friction, scarce ML talent and cultural inertia. His remedies are unglamorous: data governance and preprocessing, APIs and microservices in front of legacy systems, upskilling plus targeted hiring, and executive champions. The roadmap that follows is equally plain: assess readiness, pick high-value use cases, start with small pilots, document what worked, then scale the patterns.

## Who should watch

Engineering managers and platform leads building the business case for ML in operations, especially in regulated industries. If you want Kubeflow manifests or a self-healing controller design, this one stays at the whiteboard level; pair it with something hands-on.

## Related Conf42 talks

- Indika Wimalasuriya on [how AIOps drives operational resilience on AWS](https://www.conf42.com/DevSecOps_2024_Indika_Wimalasuriya_aiops_resilience_aws), a more operational take on the same promise.
- Yogesh Pugazhendhi and Duraisamy Rajamani on [self-healing real-time streaming pipelines with Go and AI](https://www.conf42.com/Golang_2026_Yogesh_Pugazhendhi_Duraisamy_Rajamani_building_self_healing).
- Aishwarya Pai on [MLOps in healthcare](https://www.conf42.com/MLOps_2025_Aishwarya_Pai_mlops_healthcare_scaling), for the deployment side of clinical models.

[Watch Baba Prasad Pendyala's talk](https://www.conf42.com/Machine_Learning_2025_Baba_Prasad_Pendyala_platforms_infrastructure_intelligent)

[Watch the talk on YouTube](https://youtu.be/Ixia6HDgspc).

## Watch the talk

[Architecting Intelligent Platforms: How Machine Learning Transforms Cloud Infrastructure for Business Value](https://www.conf42.com/Machine_Learning_2025_Baba_Prasad_Pendyala_platforms_infrastructure_intelligent) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

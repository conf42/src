# A checklist for ML systems that span several clouds

Conf42 Blog, 2026-11-29. https://www.conf42.com/blog/ml2025/resilient-ml-integrations-across-clouds

In short: Naga Swetha Kattula at Conf42 Machine Learning 2025 on secure, scalable and recoverable ML integrations across multiple cloud providers.

Most ML teams don't choose multi-cloud; they wake up in it. At Conf42 Machine Learning 2025, Naga Swetha Kattula, a Senior Member of IEEE, laid out a practical checklist for ML systems that span providers: which deployment model to pick, which API style fits which prediction pattern, how to lock down identity and training data, and what to do when a region disappears.

She opens with the trade. Multiple clouds get you out of vendor lock-in, and in return you pay with operational overhead, compliance work and a bigger attack surface. Her slides cite that 78% of ML deployments already span more than one cloud.

## Pick the layer you want to own

The first decision is how much of the stack you run. IaaS (EC2-style VMs and networks) gives full control for custom frameworks and specialised workloads. PaaS (SageMaker, Vertex AI, Azure ML, IBM Watson Studio) manages the frameworks and scaling so teams can focus on models. SaaS (Rekognition, Azure Cognitive Services, Google Vision AI) is close to drag-and-drop for well-defined use cases. Each step up trades flexibility for less undifferentiated plumbing.

## Match the API to the prediction

Kattula maps four integration styles to their jobs. REST is stateless, lightweight and works with almost anything. GraphQL reduces over-fetching with precise queries behind a single endpoint. gRPC brings binary, low-latency streaming for large volumes. Event-driven integration (pub/sub, queues, serverless triggers) handles asynchronous ML at scale. Later she turns that into three runtime patterns: synchronous request/response for immediate predictions under 100 ms, queue-based asynchronous inference for batch and background work, and stream processing for continuous inference.

## Identity and training data are the crown jewels

The security section is the densest. Least privilege sits at the top of her IAM pyramid, with MFA, role-based access and centralised identity underneath. Zero trust means verifying every identity and device, granting just-in-time and just-enough permissions, and monitoring behaviour continuously.

For training data she lists end-to-end encryption with key rotation, data sovereignty controls that respect regional rules, monitoring of who touches which dataset, and differential privacy to protect individual records at some cost to accuracy. Then comes the compliance alphabet: GDPR, HIPAA, the EU AI Act's risk-based approach, PCI for payment data in fraud models, and CCPA's rights to access and deletion, which reach into how you retrain.

## Spend less, recover faster

Cost advice is practical: run non-critical training on spot instances, move cold training data to cheaper storage tiers, autoscale on predicted demand and right-size instances to the workload. She cites 30 to 40% savings for properly configured ML environments. For portability she recommends containers on Docker and Kubernetes, serverless inference where you pay per prediction, and consistent versioning and monitoring across providers.

Disaster recovery closes the talk: replicate the model registry across regions with version-controlled artifacts, run multi-region deployments behind global load balancers with regular health checks and isolation tests, and design degraded modes (simplified fallback models, cached recent predictions, rules-based alternatives, retries and dead-letter queues) so a failing region means worse predictions, not none.

## Who should watch

ML platform engineers and architects formalising a multi-cloud setup, or anyone writing the non-functional requirements page of an ML design doc. Experienced cloud security folks will find the IAM material familiar, but the degraded-mode section is a useful prompt.

## Related Conf42 talks

- Naga Swetha Kattula again on [secure cross-platform integration for enterprises](https://www.conf42.com/Observability_2025_Naga_Swetha_Kattula_integration_platforms_secure), a companion talk from Conf42 Observability 2025.
- Somaning Turwale on [cloud-based disaster recovery with Azure Site Recovery](https://www.conf42.com/Chaos_Engineering_2025_Somaning_Turwale_resilience_recovery_disaster).
- Jonathan Vila on [securing microservices with a zero trust approach](https://www.conf42.com/Kube_Native_2023_Jonathan_Vila_secure_microservices_zerotrust_approach).

[Watch Naga Swetha Kattula's talk](https://www.conf42.com/Machine_Learning_2025_Naga_Swetha_Kattula_integrations_resilient_cloud)

[Watch the talk on YouTube](https://youtu.be/3kjgVh7kDHc).

## Watch the talk

[Building Resilient ML Cloud Integrations: A Practical Guide to Secure, Scalable, and Cross-Platform Architectures](https://www.conf42.com/Machine_Learning_2025_Naga_Swetha_Kattula_integrations_resilient_cloud) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

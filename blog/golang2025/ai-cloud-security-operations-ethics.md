# Running AI in the cloud needs security, ops and ethics together

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/golang2025/ai-cloud-security-operations-ethics

In short: Sanjeev Pellikoduku of SLB at Conf42 Golang 2025 on AI in the cloud as three problems, from homomorphic encryption and enclaves to bias tests and ethics boards.

Putting a model in the cloud means trusting someone else's hardware with both your data and your model weights. At Conf42 Golang 2025, Sanjeev Pellikoduku of SLB argued that integrating AI with cloud computing is really three problems at once (security, operations and ethics) and that solving one while ignoring the other two is how projects stall.

It's a strategy-level talk, about twenty minutes, and despite the title and the event, the recording stays at the architecture level; Go itself doesn't feature. Think of it as a checklist for the design review.

## Problem one: your data and your model are both targets

Sanjeev leads with security as the main brake on AI adoption in the cloud: data privacy exposure when sensitive information is processed by AI systems, too few automated security tools, and models themselves becoming assets that can be stolen, reverse-engineered or attacked with adversarial inputs. Compliance violations complete the list.

His three countermeasures are the interesting part:

- **Homomorphic encryption**, so models compute on encrypted data without ever decrypting it.
- **Secure enclaves**, hardware-isolated execution environments that protect both the model and the data it processes.
- **Federated learning**, training across decentralised devices so sensitive data never pools in one cloud repository, with model quality close to centralised training.

None of these is free (homomorphic encryption in particular costs a lot of compute), but they're the right shortlist when the threat model includes the infrastructure provider.

## Problem two: operations at multi-cloud scale

The operational section covers technical debt from bolting AI onto legacy systems, monitoring model performance and drift across distributed environments, and keeping deployment pipelines consistent across clouds. The fixes are standard platform engineering applied to AI workloads: a service mesh to secure and observe service-to-service traffic, AI systems monitoring other AI deployments to catch degradation and drift earlier, and infrastructure as code for reproducible, version-controlled environments.

The meta-monitoring idea is worth a pause. Using a model to watch models is reasonable, as long as somebody is still watching the watcher.

## Problem three: ethics as an engineering requirement

Sanjeev treats ethics as operational, not decorative. The risks are discrimination against vulnerable groups, privacy violations, black-box decisions nobody can scrutinise, and environmental cost. His framework: systematic bias testing across demographic groups, explainable-AI techniques to make decisions inspectable, and cross-functional ethics review boards. He frames this as both a moral obligation and a business one, as regulation tightens and stakeholders ask harder questions.

## A bank that did all three

The case study is a global bank facing a rise in sophisticated fraud with fragmented legacy systems. It built a zero-trust AI cloud platform with homomorphic encryption for real-time analysis, secure microservices orchestration and an ethical governance framework with automated bias checks across dozens of demographic variables. He reports better fraud-detection accuracy, fewer false positives and much faster customer responses. Parts of the recording are hard to make out here and the bank isn't named, so take the specific figures as the speaker's report.

He closes with trends: quantum-enhanced machine learning, edge-cloud hybrids and self-optimising AI systems, plus the reminder that each brings new governance questions.

## Who should watch

Architects and engineering leads planning AI workloads in regulated industries who need one page that covers security, operations and governance. Practitioners looking for implementation detail on any single technique will want a deeper talk afterwards.

## Related Conf42 talks

- [Moritz Eckert on confidential computing with Go](https://www.conf42.com/Golang_2021_Moritz_Eckert_confidential_computing_Intel_SGX_security_cloud_native), the enclave idea with actual Go in it.
- [Arun Vivek Supramanian on ethical data engineering](https://www.conf42.com/Machine_Learning_2025_Arun_Vivek_Supramanian_privacy_engineering_ethical): privacy, bias and fairness in AI systems.
- [Bhanu Maryala on automating AI ethics with MLOps-native data governance](https://www.conf42.com/MLOps_2025_Bhanu_Maryala_automating_ai_ethics).

[Watch Sanjeev Pellikoduku's talk](https://www.conf42.com/Golang_2025_Sanjeev_Pellikoduku_cloud_ai_sustainability)

[Watch the talk on YouTube](https://youtu.be/fzx6thJjdpw).

## Watch the talk

[Enhancing Cloud Computing with AI and Golang: Overcoming Challenges and Driving Sustainable Growth](https://www.conf42.com/Golang_2025_Sanjeev_Pellikoduku_cloud_ai_sustainability) at Conf42 Golang 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

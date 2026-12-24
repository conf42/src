# Lift and shift is a migration; modernisation also rebuilds the app and the data

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/devops2024/modernisation-is-not-just-migration

In short: Anupam Phoghat (Cognizant Servian) at Conf42 DevOps 2024 on why cloud modernisation means application, infrastructure and data together, mapped onto Google Cloud

Anupam Phoghat, Associate Director at Cognizant Servian, spends his Conf42 DevOps 2024 talk on a distinction that budget meetings tend to blur: moving an application to the cloud is migration, while modernisation changes the application, the infrastructure under it and the data it uses, all three together. His slide formula is blunt: App Mod + Infra Mod + Data Mod = Digital Mod.

Scope check: this is a short, high-level overview with a Google Cloud and HashiCorp reference architecture, not a migration war story. It is most useful as a shared vocabulary for a team about to argue over what modernise means in their roadmap.

## Three facets, one programme

Phoghat breaks digital modernisation into three parts, each with a short checklist:

- **Infrastructure**: virtualisation and containers (Kubernetes, Compute Engine), infrastructure as code with Terraform, serverless platforms such as Cloud Run and Cloud Functions, and network modernisation.
- **Data**: warehousing in BigQuery, data lakes and analytics on Cloud Storage, Dataflow and Dataproc, real-time streaming with Pub/Sub, and machine learning with AutoML, AI Platform and TensorFlow.
- **Application**: microservices, API-based integration, DevOps and CI/CD, domain-driven design, and decoupling business logic from the technology stack.

The benefits he lists are the standard set: agility and scalability, lower costs from not running your own hardware, security and compliance features, a better user experience and faster access to new tools.

## Where does modernisation sit in the 6 Rs?

The most practical section walks through the migration Rs (he notes vendors count five, six or seven), each with an example:

- **Retire**: discovery shows you do not need it.
- **Retain**: keep it as is until a later re-evaluation, typical for legacy systems with no business case to move.
- **Rehost**, or lift and shift: move VMs as they are, for example from a local ESX cluster to GCP VM instances. Fast, lower risk, often the first step when a data centre lease is ending.
- **Replatform**, or lift and reshape: same core architecture, but swap pieces for managed ones, often the database backend for the provider's managed equivalent.
- **Repurchase**: replace with SaaS, such as moving a web application firewall to Cloud Armor with managed rules, or self-run email to a hosted service.
- **Refactor or re-architect**: redesign as cloud native, for instance moving an on-premises Oracle database to Cloud Spanner, or splitting a monolith into services on Cloud Run or Cloud Functions.

Only the last one is what he calls application modernisation, and it is the expensive one. "Rearchitecting, also called as refactoring or rebuild, is the strategy that usually leads to the highest transformation cost," Anupam Phoghat said at Conf42 DevOps 2024. The payoff is full use of the cloud and no dependency on custom hardware or proprietary platforms.

## A reference architecture, left to right

He sketches one possible Google Cloud and HashiCorp layout rather than a prescription. External traffic comes through Cloud Load Balancing and Cloud Armor, with Apigee or Cloud Endpoints for APIs. Cloud Build works with Terraform and Packer for infrastructure as code. Secrets live in Secret Manager or HashiCorp Vault, with encryption keys in KMS. Images go to Artifact Registry and are gated by Binary Authorization, so only signed images from verified sources deploy. Compute runs on Cloud Run, GKE or Cloud Functions; data on Cloud Storage, Cloud SQL, Firestore or Memorystore, with Pub/Sub or Eventarc for events; observability through the Cloud Operations suite; and analytics in BigQuery and Data Studio.

## Migration or modernisation?

He closes with a comparison worth borrowing for any planning doc:

- **Focus**: modernisation improves the application architecture; migration moves it.
- **Scope**: modernisation covers infrastructure, data and application; migration covers application and infrastructure.
- **Trigger**: modernisation usually starts with performance problems or new capabilities; migration with a data centre lease running out.
- **Benefit**: modernisation uses the cloud's full potential; migration mainly buys scalability and flexibility.

## Who should watch

Architects, delivery leads and managers who need a clean vocabulary for cloud programmes, especially on Google Cloud. Engineers looking for implementation detail, metrics or lessons from a real migration will want to pair it with something more hands-on.

## Related Conf42 talks

- Hareesh Iyer on [modernising monoliths into microservices](https://www.conf42.com/Cloud_Native_2024_Hareesh_Iyer_modernize_monoliths_microservices).
- Richard Lees and Jorge Alvarez on [monolith to microservice modernisation](https://www.conf42.com/Cloud_Native_2024_Richard_Lees_Jorge_Alvarez_monolith_microservice_modernization).
- Rajkumar Chindanuru on [legacy modernisation strategies](https://www.conf42.com/Golang_2025_Rajkumar_Chindanuru_legacy_modernization_strategies).

[Watch Anupam Phoghat's talk](https://www.conf42.com/DevOps_2024_Anupam_Phoghat_demystifying_modernisation_cloud)

[Watch the talk on YouTube](https://youtu.be/J6nTNp3Q0Is).

## Watch the talk

[Demystifying Modernisation: True Potential of Cloud Technology](https://www.conf42.com/DevOps_2024_Anupam_Phoghat_demystifying_modernisation_cloud) at Conf42 DevOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

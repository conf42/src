# Cloud agnostic by running everything in Kubernetes is a worse data center

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/cloud2024/kubernetes-everything-builds-worse-data-center

In short: Abhay Dutt Paroha (Schlumberger) at Conf42 Cloud Native 2024 on strategic lock-in, facades and tenant context for cloud-agnostic multi-tenant SaaS

The popular recipe for avoiding cloud lock-in is to put everything in containers on Kubernetes and walk away. At Conf42 Cloud Native 2024, Abhay Dutt Paroha, Software Team Leader at Schlumberger, explains why that recipe quietly turns your team into the operators of a home-made data center, and what he does instead when building cloud-agnostic, multi-tenant SaaS: strategic lock-in, a facade layer, and a tenant ID that travels through every request, log line and metric.

He speaks from building a few of these systems for real-time upstream operational data in the oilfield, so the advice is shaped by teams that had to keep them running.

## Why is running everything on Kubernetes not enough?

He sets up the straw man and then knocks it over. Need messaging? RabbitMQ or Kafka in a container. Cache? A Redis cluster in containers. A database, object storage, monitoring? PostgreSQL, MinIO and the ELK stack, all in containers. Every one of them now needs patching, upgrading and babysitting.

"Simple answer. Use Kubernetes and you are done," Abhay Dutt Paroha said at Conf42 Cloud Native 2024, before pointing out that one of the reasons companies moved to the cloud in the first place was to cut engineering effort. Running your own copies of managed services reverses that. In his words, instead of using what the provider offers, "we are creating an often worse data center or infrastructure."

He adds the less obvious leaks in the abstraction:

- **Stateful workloads** on StatefulSets bring their own storage, networking, security and monitoring headaches.
- **Data residency**: a system for a bank has GDPR to satisfy, so the provider's actual data center map matters, and so do failover and latency.
- **Networking differences**: Google Cloud's VPC is a global resource, unlike AWS and Azure. Ingress is free, egress is not, and each provider prices it differently.
- **Infrastructure as code** bakes the provider in. Moving Terraform from GCP to Azure, he compares to porting an application from Java to Go: the concepts survive, the code does not.

## Strategic lock-in plus a facade

His fix has two halves. First, accept lock-in where it is cheap to undo: use managed products that have a counterpart on the other clouds (Cloud SQL and Azure Database for PostgreSQL, GKE and EKS, Bigtable and DynamoDB, Knative for serverless), and keep Kubernetes for running your own services rather than your databases and brokers.

Second, keep your own code ignorant of the provider. A cloud-agnostic microservice talks to a messaging facade, and the facade talks to a provider adapter for Pub/Sub, Azure Service Bus or SNS. Switching clouds means writing a new adapter while the service stays untouched. It is the classic Gang of Four facade, applied at the infrastructure seam.

## What changes when the app is multi-tenant?

The second half of the talk walks through the SaaS fundamentals: onboarding, authentication and authorization, data partitioning, tenant isolation, metering and billing, and tenant-aware operations. Tenancy touches every layer, from feature flags in the front end and throttling at the API gateway down to partitioning in the data layer.

The code difference is small and important. A plain API reads a key and queries DynamoDB; the SaaS version also reads a tenant ID from the request, because without it you cannot isolate data, meter usage or bill anyone. Options for carrying that tenant context include a JWT claim, a query string parameter, a custom header such as an x-tenant-id, or a separate lookup service, which he warns becomes a single point of failure.

Two practical habits follow. Put the code that reads the authorization header, gets the token and extracts the tenant ID in a shared library so every service does it the same way. And push the tenant context into structured logs and into metrics via an OpenTelemetry collector, so per-tenant behaviour is visible.

## Silo, pool or bridge?

For data partitioning he compares three models: a database per tenant (silo), a shared schema with an indexed tenant ID column (pool), and one database with a schema per tenant (bridge). He personally went with the bridge for the isolation it gives, while stressing it is a per-microservice decision driven by compliance, performance, data distribution and noisy neighbours. Isolation is a separate question: either every tenant gets its own environment, or a shared environment enforces isolation through runtime policies fetched from a tenant access manager before touching any resource.

## Who should watch

Engineers and leads designing a SaaS product that must run on more than one cloud, or that has just signed its second big customer with its own compliance rules. It is an architecture talk with diagrams and illustrative code, not a live demo.

## Related Conf42 talks

- Handoyo Sutanto on [going cloud agnostic](https://www.conf42.com/Cloud_Native_2022_Handoyo_Sutanto_freedom_flexibility_going_cloud_agnostic) at Conf42 Cloud Native 2022.
- Shinu Pushpan on [SaaS multi-tenancy security](https://www.conf42.com/Cloud_Native_2025_Shinu_Pushpan_saas_multitenancy_security).
- Waqas Khan on [multi-tenancy optimization strategy](https://www.conf42.com/Cloud_Native_2025_Waqas_Khan_multitenancy_optimization_strategy).

[Watch Abhay Dutt Paroha's talk](https://www.conf42.com/Cloud_Native_2024_Abhay_Dutt_Paroha_cloud_agnostic_application)

[Watch the talk on YouTube](https://youtu.be/90yH2pe5-0U).

## Watch the talk

[Cloud agnostic & multi tenant application challenges and solutions](https://www.conf42.com/Cloud_Native_2024_Abhay_Dutt_Paroha_cloud_agnostic_application) at Conf42 Cloud Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

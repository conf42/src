# Ports and adapters let you change your cloud mind later

Conf42 Blog, 2026-12-05. https://www.conf42.com/blog/cloud2025/ports-and-adapters-keep-cloud-choices-open

In short: Asher Sterkin at Conf42 Cloud Native 2025 on using the Ports and Adapters pattern to keep cloud infrastructure choices reversible as a system grows.

Most cloud infrastructure decisions are made on taste and then defended as facts. At Conf42 Cloud Native 2025, Asher Sterkin, a software technology expert with about 40 years in the industry, argued that you can't avoid deciding too early, but you can make those decisions cheap to reverse, by applying Alistair Cockburn's Ports and Adapters pattern systematically to cloud architecture.

## The problem with early decisions

Asher's opening is the dilemma every growing system meets. What suits a large, mature system is too expensive and complex at the start. Early-stage shortcuts block growth later. And cloud vendors ship new features constantly, so a custom solution built last year may now be obsolete, or a risk.

He then lists how many choices there are: which cloud (or whether Kubernetes counts as one), compute (VMs, Lambda, containers, Step Functions), storage (relational, non-relational, blob), internal messaging (queues, pub/sub, streaming), external interfaces (load balancer, API Gateway, AppSync for GraphQL), observability, deployment tooling (CloudFormation, CDK, Helm, Terraform, OpenTofu, Pulumi), and the language and runtime combinations on top. Rarely is there one clear-cut answer.

## How decisions really get made

We're supposed to decide on facts: workload, SLAs for latency and throughput, security, cost, time to market, brownfield constraints. In practice, Asher says, decisions come from faith, experience from the last project whether relevant or not, likes and dislikes, hype, and the opinion of the most senior person in the room.

His alternative is set-based engineering. Early on you know little about interfaces, load, security changes or even the target market, so evaluate several candidates and keep as many options open as possible. Converge gradually, usually to a few configurations matching your environments, and lock one for production. Then expect feedback and metrics to send you back to the start with new candidates.

## Isolate the core, plug in the cloud

Ports and Adapters (also called hexagonal architecture) is what makes that loop affordable. Application logic knows nothing about the infrastructure it runs on. It talks through ports, which Asher describes as slightly more than interfaces: a collection of interfaces sharing a technology choice and the data flowing through them. Each port can have several adapters on different infrastructure, plugged in by a configurator that can be static or dynamic.

He uses the BlueZone example from the book, a parking system where drivers buy tickets and inspectors check cars. Use cases give the primary ports: driving ports for the driver and the inspector, a driven port for the payment service. The event flow gives secondary ports: a database, and, nicely, the current time, which the ticket logic needs and which you really don't want hard-wired.

## Let requirements pick the adapter

From there, requirements choose adapters. Stable schema plus ad hoc queries points to Postgres; a flexible schema to a document store like MongoDB; very high throughput and low latency to Cassandra. Regulators, customers and legacy integrations usually pick the cloud. Time to market pushes toward that cloud's serverless options; on AWS he lists Lambda with API Gateway or AppSync, Amazon MQ, Aurora Serverless, DocumentDB, Keyspaces and CDK.

Then production feedback arrives: too expensive, too slow, a missing feature. Now the alternatives are real options (Neon instead of Aurora, MongoDB Atlas, DataStax for Cassandra, Kubernetes behind a load balancer when steady high load makes Lambda a poor fit, Helm or Pulumi for deployment), and because the core only knows ports, swapping is an adapter change rather than a rewrite.

## Who should watch

Architects and tech leads on young systems who already sense that today's serverless stack won't be tomorrow's, and teams stuck mid-migration because infrastructure calls are threaded through business logic. It's a pattern talk, short on code and long on reasoning; Asher calls it the tip of the iceberg.

## Related Conf42 talks

- [Luca Mezzalira on hexagonal architecture with serverless](https://www.conf42.com/JavaScript_2021_Luca_Mezzalira_hexagonal_architecture_serverless), the same pattern applied to Lambda code.
- [Yan Cui on patterns for efficient serverless](https://www.conf42.com/Cloud_Native_2024_Yan_Cui_patterns_efficient_serverless), for when the serverless adapter is the one you keep.
- [Lawrence Finn on breaking out of the cloud with a sidecar](https://www.conf42.com/Cloud_Native_2021_Lawrence_Finn_multicloud_breaking_cloud_sidecar), another route to avoiding provider lock-in.

[Watch Asher Sterkin's talk](https://www.conf42.com/Cloud_Native_2025_Asher_Sterkin_cloud_flexibility_ports__adapters)

[Watch the talk on YouTube](https://youtu.be/pE36L9rSsVk).

## Watch the talk

[Focus on Core Value and Keep Cloud Infrastructure Flexible with Ports & Adapters](https://www.conf42.com/Cloud_Native_2025_Asher_Sterkin_cloud_flexibility_ports__adapters) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

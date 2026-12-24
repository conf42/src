# A field guide to moving a monolithic SaaS app onto AWS Lambda

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/sre2025/monolith-to-serverless-saas-aws-roadmap

In short: Srikar Kompella of Prime Video & Amazon Studio at Conf42 SRE 2025 on migrating SaaS monoliths to serverless microservices on AWS, step by step.

Serverless migrations fail less often when you start with the right candidates: stateless services with spiky traffic, not the core of the monolith. At Conf42 Site Reliability Engineering (SRE) 2025, Srikar Kompella, Software Engineer at Prime Video & Amazon Studio, gave a long, structured tour of moving SaaS applications from monoliths to serverless microservices on AWS, covering decomposition, the service catalogue, CI/CD, security and analytics, and closing with a migration roadmap.

Set expectations correctly: this is a reference-style talk built on industry studies and anonymised case studies, not a war story from Prime Video's own systems. Its value is breadth, and the roadmap at the end.

## The monolith tax

Srikar's diagnosis of the monolith is one most SaaS teams will recognise. Tightly coupled components mean small changes trigger testing across the whole application, and release cycles stretch from days to weeks. He cites a study putting monolith feature releases at about 12 weeks versus three weeks with microservices.

Scaling is the other tax. Because you cannot scale components independently, you provision for the peak all year: his example is an e-commerce platform sized for Black Friday traffic in every month that is not November. Add technology lock-in, one shared database becoming a contention point, slower onboarding of new developers, and a single failure that can take everything down.

## Cut along business lines, then strangle

The decomposition advice is solid and familiar. Split by business domain rather than technical layer, using domain-driven design, event storming and context mapping to find natural service boundaries. Define versioned, well-documented API contracts (OpenAPI helps) so services evolve independently. Extract incrementally with the strangler pattern, high-value and low-risk pieces first. Add a service mesh for discovery, circuit breaking, retries and observability. And align the architecture with how the organisation is actually structured, because Conway's law does not care about your diagram.

## The AWS kit, piece by piece

The middle of the talk is a guided catalogue. AWS Lambda is the compute foundation, with event-driven execution, automatic scaling and per-millisecond billing. Around it: Aurora Serverless for databases with variable load, API Gateway for secure APIs with request validation and caching, EventBridge as the event bus between decoupled services and SaaS providers, S3 for storage and event triggers, and CloudWatch for logs, alarms and dashboards that can kick off automated remediation.

The anonymised case studies make the pitch concrete: a fintech that moved transaction processing to Lambda and DynamoDB and reports a 45% infrastructure cost cut, a healthcare analytics platform reporting 52% lower operating expenditure, and a retail recommendation engine brought down to 200 millisecond responses.

## Pipelines and least privilege are not optional

Srikar is firm that serverless needs mature DevOps. Infrastructure as code with CloudFormation or the Serverless Framework, builds with CodeBuild, CodePipeline deploying functions, API configuration and database changes together, ephemeral test environments, contract tests for APIs, and canary deployments combined with feature flags.

Security shifts to the function level: one tightly scoped IAM role per Lambda, secrets in AWS Secrets Manager with automatic rotation, strict schema validation at the API Gateway boundary, dependency scanning in CI/CD, and KMS for encryption at rest and in transit. He also sketches a serverless analytics pipeline (EventBridge, Kinesis, Lambda, S3 and Redshift, QuickSight) for real-time business intelligence.

## Where to start

The roadmap is the part to take home. Assess the current architecture first. Pick stateless services such as API endpoints and data transformation tasks. Look for variable or unpredictable workloads; services with a peak-to-trough traffic ratio of five to one or higher benefit most from Lambda's scaling and pay-per-use model.

## Who should watch

Teams scoping a serverless migration for a SaaS product on AWS, and engineers who want one session that names every moving part. The statistics are numerous and come from cited studies rather than measurements shown in the talk, so use them as prompts for your own benchmarks.

## Related Conf42 talks

- [Journey from monolith to microservices on AWS](https://www.conf42.com/Cloud_Native_2022_Lerna_Ekmekcioglu_monolith_microservices_aws) by Lerna Ekmekcioglu tells a migration story with the same destination.
- [Chaos engineering for serverless with AWS Fault Injection Simulator](https://www.conf42.com/Chaos_Engineering_2022_Gunnar_Grosch_serverless_aws_fault_injection_simulator) by Gunnar Grosch tests what you built.
- [Serverless Security Top 10](https://www.conf42.com/Cloud_Native_2022_Tal_Melamed_serverless_security) by Tal Melamed expands the function-level security section.

[Watch Srikar Kompella's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Srikar_Kompella_transforming_saas_serverless)

[Watch the talk on YouTube](https://youtu.be/PlEt2TaUJUU).

## Watch the talk

[Transforming SaaS with Serverless Architectures: A Data-Driven Approach to Migrating from Monoliths to AWS Cloud Microservices](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Srikar_Kompella_transforming_saas_serverless) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

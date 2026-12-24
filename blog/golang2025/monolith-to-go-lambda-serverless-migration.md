# Migrating a monolithic SaaS to Go on AWS Lambda, one slice at a time

Conf42 Blog, 2026-12-02. https://www.conf42.com/blog/golang2025/monolith-to-go-lambda-serverless-migration

In short: Srikar Kompella of Prime Video & Amazon Studios at Conf42 Golang 2025 on moving a monolith to serverless Go on AWS with the strangler pattern.

On AWS Lambda you pay for every millisecond your function runs, so a language that starts fast and runs lean shows up straight on the bill. At Conf42 Golang 2025, Srikar Kompella, a senior software engineer at Prime Video & Amazon Studios, combined that argument for Go with a full playbook for breaking a monolithic SaaS into serverless pieces, finishing with an e-commerce migration that went from monthly releases to several deployments a day.

It is a long, methodical talk. The Go part is the why; the bulk is the how of the migration.

## Go and Lambda are a good match on cold starts

Srikar's Go case is about the economics of serverless. A compiled binary means fast execution and a small package. In the test he describes, Go cold starts measured 10 to 20 milliseconds against 100 to 200 for Python doing the same task. Goroutines let one function handle many concurrent events without threading headaches, and the garbage collector keeps memory, which Lambda also bills, under control.

He compares Go with the usual alternatives fairly: Java has a rich ecosystem but JVM start-up hurts rarely called functions; Node.js is popular but its single thread becomes a bottleneck on CPU-heavy work; Python is great for development speed but uses more memory and runs slower in production.

## Carve along domain boundaries first

The migration method starts with domain-driven design: find the logical boundaries, begin with the components that have the fewest dependencies, and prioritise by complexity and impact. Then extract microservices, each with its own data store, talking through versioned APIs on API Gateway. Then turn them into single-responsibility Lambda functions triggered by API Gateway, S3, DynamoDB or EventBridge events.

## Move traffic with the strangler pattern

Traffic moves gradually. The strangler pattern replaces monolith features one at a time, feature flags switch new paths on and off without a deploy, and canary releases send a small share of traffic to the new components first. Close monitoring and quick rollbacks make the whole thing reversible, which is the property that lets you sleep during a migration.

## The database is the hard part

Srikar is candid that the database is the biggest challenge. His mapping: MySQL or PostgreSQL to Aurora Serverless; heavier relational systems split between DynamoDB for high-throughput access and Aurora for complex queries; MongoDB to DocumentDB or DynamoDB; Redis or Memcached to ElastiCache or DAX. Going to DynamoDB means designing for access patterns instead of a relational schema, a rewrite of how you think, not just where data lives.

Not everything has to go serverless either. His hybrid model keeps stateful services on ECS or EKS, uses managed services like RDS and OpenSearch, and leaves long-running, GPU or legacy jobs on EC2.

## The e-commerce case study

The worked example is a platform whose transactions slowed by 400% at peak. The team prioritised inventory and payments, moved the product catalogue from MySQL to DynamoDB with a dual-write approach for zero downtime, then rebuilt payment processing as Lambda functions behind API Gateway with an event-driven design. That step alone gave a 30% infrastructure cost cut and 50% better peak response times. The completed serverless platform reached an 80% cost reduction in normal operation and handled 10x traffic surges.

## Who should watch

Teams planning to move a monolith to AWS serverless, especially if Go is on the table. The list of challenges, from cold starts and provisioned concurrency to eventual consistency, circuit breakers and least-privilege IAM per function, is a good pre-flight checklist.

## Related Conf42 talks

- [Durgaprasad Budhwani on serverless apps with gqlgen and AWS Lambda](https://www.conf42.com/Golang_2023_Durgaprasad_Budhwani_serverless_scalable__costeffective_apps_gqlgen_aws_lambda), another Go take.
- [Savas Ziplies on going serverless with Go](https://www.conf42.com/Golang_2022_Savas_Ziplies_serverless).
- [Gunnar Grosch on chaos engineering for serverless with AWS Fault Injection Simulator](https://www.conf42.com/Chaos_Engineering_2022_Gunnar_Grosch_serverless_aws_fault_injection_simulator).

[Watch Srikar Kompella's talk](https://www.conf42.com/Golang_2025_Srikar_Kompella_serverless_migration_aws)

[Watch the talk on YouTube](https://youtu.be/cUJ3sEp3-Uo).

## Watch the talk

[Leveraging Golang for Serverless SaaS Migration: Scalability, Cost Efficiency, and Agility on AWS](https://www.conf42.com/Golang_2025_Srikar_Kompella_serverless_migration_aws) at Conf42 Golang 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

# How a serverless migration cut costs and failures together

Conf42 Blog, 2026-12-01. https://www.conf42.com/blog/sre2025/serverless-migration-cut-costs-and-incidents

In short: Tarun Kumar Chatterjee of Presidio at Conf42 SRE 2025 on moving to AWS Lambda, DynamoDB and API Gateway, from proof of concept to cold-start tuning.

Paying for servers that sit idle while also falling over on traffic spikes is the worst of both worlds, and it is where Tarun Kumar Chatterjee's team started. At Conf42 Site Reliability Engineering 2025, Tarun, .NET Senior Lead Developer at Presidio, told the story of their move from traditional cloud services to a serverless architecture on AWS, and reported infrastructure costs down 62%, operational failures down 78% and deployment frequency up 3.5 times.

It is a practitioner's migration story, light on code and heavy on sequencing: what they used, how they won over sceptics, and what broke in observability and cost along the way.

## Why they moved

The problems were the familiar trio. Costs grew faster than business needs, with underutilised servers draining money. Engineers spent too much time managing servers instead of shipping features. And the architecture could not absorb sudden traffic spikes, which caused customer-facing failures.

Tarun is careful to say serverless was not picked as a one-size-fits-all answer. It was chosen for automatic scaling, pay-per-use pricing that removes over-provisioning, and time handed back to engineers.

## The AWS kit

The stack is standard AWS serverless: Lambda for business logic, DynamoDB as the managed NoSQL store, API Gateway for endpoints, S3 for static assets and data, CloudWatch Logs for monitoring, and Secrets Manager for credentials. Docker and Amazon EKS stayed in the picture for workloads that suited containers, which is a healthy sign; a migration that pretends everything fits in a function usually ends with a 15-minute timeout.

## Proofs of concept beat slide decks

Engineers doubted serverless on performance, scalability and risk. The team answered with proof-of-concept projects, early adopters inside the teams who became advocates, and metrics on cost, incidents and deployment frequency. The rollout followed the same caution: break the monolith into function-sized pieces, start with a pilot on non-critical workloads, refactor services to be stateless, and build serverless-specific CI/CD pipelines.

## Observability gets harder before it gets better

The most useful section covers what got worse. Distributed tracing across many functions is harder, each function's execution context is limited, cold starts add unpredictable latency, and resource use varies a lot. Their fixes: end-to-end correlation IDs on every request, centralised structured logging, per-function dashboards, and dynamic alerting based on statistical baselines rather than fixed thresholds.

## Cost tuning is a continuous job

On cost, Tarun lists four practices. Right-size memory per function with automated tests, because memory drives both speed and price. Reduce deployment package size and use provisioned concurrency on critical paths to tame cold starts. Watch execution durations so functions creeping toward their timeout get fixed before they cause costly timeout loops. And enforce tagging standards and deployment policies so the estate stays manageable.

Developer satisfaction, he reports, reached 94% as people spent their time on product work instead of infrastructure.

## Who should watch

Teams planning a move from VMs or containers to AWS serverless who want the order of operations and the observability and cost traps, not a Lambda tutorial. If you are already deep in serverless, the correlation-ID and memory-tuning sections are a useful checklist.

## Related Conf42 talks

- [Yan Cui of Lumigo with money-saving tips for the frugal serverless developer](https://www.conf42.com/DevOps_2025_Yan_Cui_serverless_saving_tips) at Conf42 DevOps 2025.
- [Srikar Kompella of Prime Video on serverless SaaS migration with Go on AWS](https://www.conf42.com/Golang_2025_Srikar_Kompella_serverless_migration_aws) at Conf42 Golang 2025.
- [Neetu Gangwani on energy-efficient, cost-optimised serverless computing](https://www.conf42.com/Cloud_Native_2025_Neetu_Gangwani_costoptimized_serverless) at Conf42 Cloud Native 2025.

[Watch Tarun Kumar Chatterjee's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Tarun_Kumar_Chatterjee_complexity_clarity_our), part of [Conf42 SRE 2025](https://www.conf42.com/sre2025).

[Watch the talk on YouTube](https://youtu.be/Lgki-2gTlqk).

## Watch the talk

[From Complexity to Clarity: Our Serverless Journey That Slashed Costs While Boosting Developer Velocity](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Tarun_Kumar_Chatterjee_complexity_clarity_our) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

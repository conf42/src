# Where serverless AWS bills leak, from CloudWatch logs to 10 GB Lambdas

Conf42 Blog, 2026-12-07. https://www.conf42.com/blog/devops2025/frugal-serverless-aws-cost-tips-yan-cui

In short: Yan Cui, AWS Serverless Hero at Lumigo, at Conf42 DevOps 2025 on billing alarms, CloudWatch log costs, right-sizing Lambda memory and Lambda-to-Lambda calls.

On many serverless AWS accounts, CloudWatch costs more than the application it is watching, sometimes several times more. That was one of the first findings in Yan Cui's talk at Conf42 DevOps 2025. Yan, AWS Serverless Hero, Developer Advocate at Lumigo and independent consultant, has been on AWS since 2010 and collects money-saving tips the way some people collect stamps. He warned the audience to get ready to drink from the fire hose, and he was not exaggerating.

## Set billing alarms before anything else

Tip one is the first thing he does in any new account. Billing alarms lag by a few hours, but a few hours beats finding out when the invoice lands. His example is the team at PostNL, the Dutch national delivery service, experienced serverless users who shipped a one-line change that broke secret caching. Lambda functions started calling Secrets Manager on every invocation instead of once at cold start, across hundreds of millions of requests a day, and the billing alarm caught it within days. The damage was a few thousand dollars; hearing about it from the finance team weeks later would have been far worse.

## CloudWatch Logs is the usual top line

Yan's log advice is the most immediately actionable part:

- **Structured logging with deliberate log levels**: in production, record info and above, and sample a small share of debug logs (he suggests something like 5 to 10% of invocations) so you have debug data for every code path without redeploying when things break.
- **Set log retention**: the default is never expire. Logs lose value fast, so seven, 14 or 30 days is usually plenty.
- **Stop paying twice**: if you ship logs to another vendor, you still pay CloudWatch ingestion first. Lambda extensions with the Telemetry API can send logs straight to a third party, and an IAM tweak stops the function writing to CloudWatch at all.
- **Trim system messages**: with the log format set to JSON, Lambda's system log level setting controls the per-invocation start, end and report lines. At billions of invocations a month, those add up. Yan worked out by experiment which messages appear at which level, since the docs do not say.

He also plugs Lumigo's log management, which treats each log line as an event you can build metrics and alerts on; a disclosure worth noting, since he works there.

## More memory is a dial you can turn the wrong way

Lambda's one performance lever is memory, and cost scales with it. A client rendering hand-drawn style videos gave a function the full 10 GB to speed it up, and found it costing around $10,000 a month. The catch: past 1.8 GB you get a second CPU core, and at 10 GB you have six, but their Node.js renderer ran on a single event loop with no workers or child processes. They paid for six cores and used one. Dropping memory to 1.8 GB fixed it. That one function accounted for over 99% of their serverless spend, which is Knuth's critical 3% in action. Yan points to Alex Casalboni's Lambda Power Tuning state machine for finding the sweet spot.

ARM is about 25% cheaper per millisecond than x86, but some of his workloads ran 60% slower on it, which makes ARM more expensive overall. Where it shines is IO-bound functions that mostly wait on slow third-party services.

## Lambda-to-Lambda calls are usually a design smell

Synchronous Lambda-to-Lambda invocation means paying for the caller to sit and wait while the callee runs. Inside one service boundary, merge them and keep modularity in the code, not the infrastructure. Across services it is worse: you couple consumers to your function name, region and runtime choice. Give them an HTTP API instead, so you can move to Fargate later without anyone noticing. Async invocations within a service are fine for secondary work like analytics, with built-in retries and a dead-letter queue.

The rest of the talk keeps going: removing an SQS hop and a second function cut cost and latency for one team, caching at every layer, knowing that ALB gets pricier than API Gateway with large payloads, Werner Vogels's Frugal Architect laws about aligning cost with revenue, and when Lambda function URLs beat API Gateway.

## Who should watch

Anyone with an AWS bill that has a serverless line on it. It is dense, practical and full of real client stories; take notes.

## Related Conf42 talks

- [Neetu Gangwani on cost-optimised serverless](https://www.conf42.com/Cloud_Native_2025_Neetu_Gangwani_costoptimized_serverless) at Conf42 Cloud Native 2025.
- [Luciano Mammino on writing Lambdas in Rust](https://www.conf42.com/Cloud_Native_2023_Luciano_Mammino_lambdas_rust).

[Watch Yan Cui's talk](https://www.conf42.com/DevOps_2025_Yan_Cui_serverless_saving_tips)

[Watch the talk on YouTube](https://youtu.be/oiLPU2DwiDM).

## Watch the talk

[Money-saving tips for the frugal serverless developer](https://www.conf42.com/DevOps_2025_Yan_Cui_serverless_saving_tips) at Conf42 DevOps 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

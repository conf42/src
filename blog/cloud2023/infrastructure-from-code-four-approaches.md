# Infrastructure-from-code wants your Lambda to stay unnamed

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/cloud2023/infrastructure-from-code-four-approaches

In short: Ala Shiban (Klotho) at Conf42 Cloud Native 2023 on infrastructure-from-code: tools that infer cloud resources from app code, four ways to build them

Infrastructure as code still means somebody writes the Lambda, the API Gateway and the IAM policy by hand. At Conf42 Cloud Native 2023, Ala Shiban, co-founder of Klotho, who previously led teams on Visual Studio at Microsoft,, mapped the state of infrastructure-from-code (IfC) in 2023: tools that read your application code, work out which cloud resources it needs, and create and maintain them for you. His short tour covers what IfC is, the four ways tools try to do it, and the nine dimensions that separate them.

## How is infrastructure-from-code different from infrastructure-as-code?

With IaC (Terraform, Pulumi, CloudFormation, CDK) you describe the infrastructure and then wire the application to it through injected configuration or environment variables. IfC flips the direction: the application code is the input, and the tool infers the infrastructure. Shiban admits the name is not great, and his slides spell out the longer version: infrastructure, inferred, from application code.

His example is a plain Python app using the Redis SDK and FastAPI. Run an IfC tool over it and out come an API Gateway, a Lambda to run the code, an ElastiCache instance behind the Redis calls, plus the VPCs and policies that make it deployable. "Nowhere did it say Lambda," he points out, and depending on the tool you can swap the underlying technology without touching the application code. The aspiration is what he calls universal backend code: one codebase that runs on different clouds, services and architectures and adapts as requirements change.

## Why bother: the 63% problem

The pitch starts with an old joke. If you got a dollar for every tool that promised you could just focus on the business logic, you would be rich: VMs, SOA, microservices, containers, Mesos, serverless, now Kubernetes. The slides list 24 steps for moving a modest app onto Lambda, DynamoDB, SNS and then EKS, and step 14 is a cheeky note that there are so many steps you did not even notice it. Then come the follow-up requests: run it on Azure and GCP too, add multi-region, split that service in two, merge those three to save money, add gRPC.

The number behind the joke comes from Klotho's own research: "only 63% of engineering capacity in midsized companies is dedicated to feature development," Shiban said at Conf42 Cloud Native 2023. The rest goes on plumbing like the list above.

## Four ways to infer infrastructure

Shiban sorts the tools into four approaches, each with its catch:

- **SDK based.** Developers call a custom SDK, and the tool infers infrastructure from how the code uses it. Predictable, but the SDK is always one step behind new cloud features, and you give up the breadth of community libraries.
- **Language based.** A new cloud-centric programming language with distributed-computing constructs built in. Elegant, but developers abandon years of ecosystem expertise, and the company now hires for a language few people know. Sometimes this works out, as with TypeScript, and often it does not.
- **Annotations based.** Annotate existing code, for example marking a Node.js event emitter as pub/sub so the tool backs it with SNS, SQS or Kafka. The developer still just emits events. The cost is heavy static analysis across an exploding set of libraries, languages and clouds, and an annotation system that keeps wanting to grow into a full DSL.
- **Hybrid / framework based.** Mixes of the above, such as an SDK with some annotations.

## Nine ways to compare the tools

He then compares the 2023 players along license (open source, source available, closed), languages supported, developer interface, security (most generate least-privilege IAM policies from the dependency graph they already computed), IaC support, low-level configurability, hosting model (PaaS, self-hosted, or both), backing technologies (proprietary, preselected or adaptable), and cloud portability. The full matrix lives at klo.dev/ifc.

## What happens to the platform team?

His answer is reassuring for infra people. Platform teams keep writing organisation-specific Terraform where it matters, and run an IfC tool in the middle that translates developer code into cloud resources using their standards and enforces policy per team or technology. Developers write application code, platform teams set the rules, and the two work together while staying independent. Keep in mind it is a co-founder of one of the IfC tools giving the overview, though he spends most of the time on the category rather than on Klotho.

## Who should watch

Platform engineers who want a vocabulary for the IfC tools pitching them, and developers tired of writing IAM policies. At under 20 minutes it is a quick taxonomy, not a tutorial for any single tool.

## Related Conf42 talks

- Ran Isenberg on [AWS CDK best practices from the trenches](https://www.conf42.com/Cloud_Native_2023_Ran_Isenberg_aws_cdk_best_practices), the IaC side of the same event.
- Hila Fish on [Terraform practices](https://www.conf42.com/Cloud_Native_2022_Hila_Fish_terraform_practices) at Conf42 Cloud Native 2022.
- Roberth Strand on [GitOps with Terraform and Kubernetes](https://www.conf42.com/DevOps_2023_Roberth_Strand_achieve_gitops_terraform_kubernetes).

[Watch Ala Shiban's talk](https://www.conf42.com/Cloud_Native_2023_Ala_Shiban_infrastructurefromcode)

[Watch the talk on YouTube](https://youtu.be/Yx4eM9Sh-fY).

## Watch the talk

[The State of Infrastructure-From-Code 2023](https://www.conf42.com/Cloud_Native_2023_Ala_Shiban_infrastructurefromcode) at Conf42 Cloud Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

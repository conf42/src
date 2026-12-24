# AI that writes the Terraform and the IAM policy, so you design the system

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/devops2024/ai-writes-terraform-and-iam-policies

In short: Saurav Panda (Cloud Code AI) at Conf42 DevOps 2024 on AI for DevOps resource management, from natural-language IaC to least-privilege IAM and self-healing

Saurav Panda, founder and CEO of Cloud Code AI, makes a big-picture case at Conf42 DevOps 2024: DevOps has become a pile of automation with a steep learning curve, and AI's best job is to flatten that curve by writing the infrastructure code, the IAM policies and the first round of fixes. His two case studies, a serverless API and an AWS IAM policy generated from plain English, are the concrete bits; the rest is a map of where AI could fit in the pipeline.

Honest scope: this is a short overview talk from someone building a product in this space, with demos of Cloud Code AI's own tools. Go in expecting a tour, not a manual.

## Why does DevOps need an AI layer at all?

Panda opens with a quick history: DevOps as an idea in 2007, the #DevOps hashtag debates by 2010, adoption into the Scaled Agile Framework (SAFe) in 2015, high performers treating it as the norm by 2016, and security, privacy, policy and data folded into DevOps culture by 2019. Every step added tools, and every tool added something to learn. His closing argument is that the community's real goal should be to bring that learning curve down, so engineers spend their time designing infrastructure rather than doing manual grunt work.

## Infrastructure as code, written from a sentence

The traditional route to IaC is writing it by hand or adapting predefined templates, which he calls time-consuming and repetitive. The alternative he shows: describe the serverless API you want in natural language, and the tool picks the resources (a DynamoDB table, Lambda functions, API Gateway), wires up the IAM permissions between them, and produces a Terraform file on deploy.

"This is like a 400 line long terraform file generated in minutes," Saurav Panda said at Conf42 DevOps 2024. The slides also point to GitHub Copilot as a head start for writing IaC. Beyond generation, he lists proactive assistance: AI reviewing an infrastructure design for cost savings and efficiency, and acting as an overseer of pipeline quality and security for SREs.

## Least privilege without the guesswork

The second case study is the one worth pausing on, because anyone who has written an AWS policy by trial and error knows the pain. You ask for the services and the permissions you need, in plain language, and the generator returns a least-privilege policy to paste in. Panda calls it the tip of the iceberg: with access to how services actually connect, AI could generate dynamic IAM policies from usage patterns and behaviour, for services as well as people.

The same security section covers AI scanning code for vulnerabilities and suggesting fixes, and automating both standard and user-defined compliance checks.

## Optimisation, testing and self-healing

The rest of the talk sketches the operations side:

- **Infrastructure and resource optimisation**: use historical data, usage patterns and performance metrics to anticipate demand and allocate resources with less human intervention.
- **Automated testing**: generate test cases and push them through the pipeline.
- **Self-healing**: detect and resolve issues as they arise, before they escalate.
- **Predictive analytics**: notify teams before problems occur.
- **Anomaly detection**: scan code and data for irregularities and start corrective action.

He frames all of it with an aviation analogy: automation is an autopilot, which does not replace the pilot but lets them fly with more precision. His bolder predictions are that software will get cheaper to build, and that one day a cloud provider will handle IPs, domains and wiring on its own, which he admits is a little bit in the future.

## Who should watch

Engineers and managers who want a quick map of where AI tooling was heading in DevOps at the start of 2024, especially IaC generation and IAM. If you want benchmarks, failure modes or how to review AI-written Terraform safely, this talk does not go there; pair it with something more hands-on.

## Related Conf42 talks

- Hila Fish on [Terraform practices](https://www.conf42.com/Cloud_Native_2022_Hila_Fish_terraform_practices).
- Peter O'Neill on [securing terraform apply with Open Policy Agent](https://www.conf42.com/Site_Reliability_Engineering_2022_Peter_ONeill_terraform_apply_secured_open_policy_agent).
- Nick Hodges on [self-healing systems](https://www.conf42.com/Chaos_Engineering_2022_Nick_Hodges_self_healing_systems).

[Watch Saurav Panda's talk](https://www.conf42.com/DevOps_2024_Saurav_Panda_catalyst_resource_management)

[Watch the talk on YouTube](https://youtu.be/AXdmwIcdeNo).

## Watch the talk

[AI as a Catalyst: Redefining Resource Management in DevOps](https://www.conf42.com/DevOps_2024_Saurav_Panda_catalyst_resource_management) at Conf42 DevOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

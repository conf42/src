# Policy as code with OPA comes before infrastructure as code, not after

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/oss2020/opa-policy-as-code-before-infrastructure-as-code

In short: Josh Stella (Fugue) at Conf42 Open Source Showcase 2020 on Open Policy Agent and Rego for cloud security checks from Terraform plan to running infra

Plenty of teams say they're not ready for policy as code because they haven't finished moving to infrastructure as code. At Conf42 Open Source Showcase 2020, [Josh Stella](https://www.conf42.com/Open_Source_Showcase_2020_Josh_Stella_cloud_security__open_policy_agent_opa), co-founder and CTO of Fugue, argued the order is backwards, and made the case for Open Policy Agent (OPA) and its Rego language as the standard way to check cloud configuration, from the Terraform plan to the running account.

Fugue builds a commercial product on OPA, and he says so. The talk is mostly about OPA itself and the open-source tools around it.

## Why can't humans review cloud config anymore?

Stella's starting point is that misconfiguration is the main security risk in the cloud. Fugue's survey of more than 300 organisations running at scale found 93% concerned about a major breach due to misconfiguration. Identity and access management topped the list of worries at 66%, ahead of security group rules (59%), object storage access policies (51%) and encryption in transit being disabled (42%). His view is that IAM is effectively a network, which is why getting it right is so hard.

Two things make manual review hopeless. Compliance frameworks such as NIST, SOC 2 and the CIS benchmarks lag behind real attacks, so dangerous settings pass audits. And attackers use automation: he cites a friend's estimate that a new internet-facing resource gets scanned within about seven minutes. In the data centre, change control boards could debate firewall ports for weeks. In the cloud, developers build infrastructure through APIs as they go; he built a global network in about five minutes that morning.

## What does policy as code give developers?

His analogy is the compiler. Nobody keeps a whole program in their head; the tooling tells you when you're multiplying a string by a float. Policy as code is the same feedback loop for security: if your tooling tells you a security group exposes a port to the whole internet, you fix it without waiting for an audit. And because it's code, it's repeatable, testable, shareable and peer reviewed.

He is wary of the alternatives. Proprietary policy languages lock you to one vendor and don't make a career skill. Policy libraries bolted onto general-purpose languages, in his experience, aren't very good, because this is a domain that wants its own language. And the code lasts. "I view all lines of code as financial liabilities to the company," Josh Stella said at Conf42 Open Source Showcase 2020, so pick a policy engine that will still be around.

## What is OPA, briefly?

OPA is a CNCF project created and maintained by Styra, written in Go. Rego is declarative, closer to a query language than a program, and it validates any JSON document, which these days describes almost everything. You can run OPA as a daemon, as a microservice in your architecture, or embed it as a library; Fugue embeds it because it runs more than a billion policy evaluations a day and can't afford the network hop. The adopters list he shows includes Atlassian, Capital One, Cloudflare, Goldman Sachs, Intuit, Netflix, Pinterest and SAP.

His example rule is the KMS key rotation check: a package name, the resource type, a mapping to a CIS control, then a default of not allowed, overridden only when key rotation is enabled. A few lines, readable by anyone. A fancier VPC flow log rule imports helper libraries and still comes to about ten lines of logic in 35.

## Why policy before infrastructure as code?

Most organisations mix Terraform, CloudFormation, Ansible and console clicks. Tie your policies to one IaC tool and you need a policy set per tool. Instead, use the same Rego files at every stage: check the Terraform plan at design time, gate the CI/CD pipeline before promoting to stage or production, and keep scanning the running infrastructure, because someone in a maintenance window can still change it by hand. If you can only do one, he'd do enforcement first, then deployment, then design.

Fugue's open-source tools cover the first stages. Regula checks Terraform plans against Rego rules for AWS, GCP and Azure (for example, that ports 22 and 3389 aren't open and KMS keys rotate), and runs locally or as a GitHub Action. Fregot adds breakpoints and a faster evaluator for large data sets, about a hundred times faster than stock OPA in that case. It's written in Haskell, if that tempts you.

## Who should watch

Platform and security engineers deciding how to bring policy checks to cloud accounts, especially those stuck waiting on an IaC migration. It's a slide-led introduction with a short code walkthrough, not a hands-on workshop.

## Related Conf42 talks

- Ara Pulido on [policy as code for Kubernetes with OPA and Gatekeeper](https://www.conf42.com/Cloud_Native_2021_Ara_Pulido_poilcyascode_kubernetes_opa_gatekeeper) at Conf42 Cloud Native 2021.
- David Melamed on [Open Policy Agent as a control engine](https://www.conf42.com/Cloud_Native_2022_David_Melamed_open_policy_agent_control_engine) at Conf42 Cloud Native 2022.
- Josh Stella's other talk at the same event, [Chaos Engineering for Cloud Security: Think like a hacker](https://www.conf42.com/Open_Source_Showcase_2020_Josh_Stella_activitypup_xwiki).

[Watch the talk on YouTube](https://youtu.be/A-39YWIXyag).

## Watch the talk

[Addressing Cloud Security with Open Policy Agent (OPA)](https://www.conf42.com/Open_Source_Showcase_2020_Josh_Stella_cloud_security__open_policy_agent_opa) at Conf42 Open Source Showcase 2020.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

# Where LLMs fit in each stage of the DevOps lifecycle

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/devops2025/where-llms-fit-in-the-devops-lifecycle

In short: Ajay Krishnan Prabhakaran of Meta at Conf42 DevOps 2025 maps LLM uses across DevOps: code generation, reviews, IaC templates, chatops and docs.

Imagine a teammate who never sleeps, has read every line of the codebase and writes scripts faster than you. At Conf42 DevOps 2025, Ajay Krishnan Prabhakaran, a data engineer at Meta, used that pitch to open a guided tour of where large language models plug into DevOps work: planning, coding, testing, deployment, infrastructure and team knowledge.

Set expectations correctly: this is an introductory map, not a case study. There are no benchmarks or production numbers, and Ajay doesn't claim any. What you get is a structured checklist of places to try an LLM, which is useful if your team is still arguing about where to start.

## A map, stage by stage

Ajay walks the lifecycle in order. In planning, an LLM can look at historical data and trends to suggest improvements and realistic goals. In coding, it offers generation, suggestions and debugging help. In testing and deployment, it can automate repetitive work like running suites and deploying applications, and flag likely problems before they hit production.

That framing is the talk's main contribution. Instead of a pile of use cases, you get a pipeline with an LLM-shaped slot at each step, which makes it easier to ask which slot your team actually has a problem in.

## More than autocomplete

The code generation section goes wider than writing functions. Ajay lists boilerplate for common patterns, translating code between languages (handy during migrations), producing unit and integration tests, and tailoring output to project constraints. On the editor side: suggestions that match your style, errors flagged as you type, and refactoring for readability.

LLMs also help with code review, spotting potential issues and suggesting fixes so best practices hold across the team. That's the cheapest experiment on the list, because a reviewer bot that's wrong costs a dismissed comment, not an outage.

## Terraform templates and the cloud bill

For infrastructure as code, Ajay points to LLMs generating Terraform and Ansible templates for AWS, Azure and GCP, so provisioning becomes consistent and repeatable across environments. He also suggests exploring LLMs for cost: analysing usage patterns and resource allocation to recommend where you're over-provisioned.

That second idea is phrased as something to explore rather than a solved problem, which is the honest framing. Generated IaC still needs the same review as hand-written IaC; the talk's benefit list assumes you keep that gate.

## Chatops and docs that stay current

The collaboration section may matter most day to day. Ajay describes LLMs in chat platforms answering debugging and troubleshooting questions, acting as a central knowledge base, answering questions about code and systems, and keeping documentation current, which matters for onboarding. He frames this as closing the gap between development and operations teams. He also mentions predictive maintenance: reading logs and metrics to anticipate problems before they occur.

His outlook is more specialised models for specific DevOps tasks and deeper integration with existing tools, so teams don't have to change their toolchain to benefit.

## Who should watch

Engineering leads drafting an AI adoption plan who want a complete list of candidate use cases, and DevOps engineers new to LLMs who want the vocabulary. If you already run AI review bots and agentic remediation in production, you'll find little new; pair it with one of the case studies below instead.

## Related Conf42 talks

- Niraj Katkamwar's [Prompt-Driven Microservice & Database Evolution: Using LLMs for Automated Schema Migration and DevOps Delivery](https://www.conf42.com/Database_DevOps_2026_Niraj_Katkamwar_llm_agents_delivery) applies the idea to schema changes.
- Deepanshu Kukreja's [AI Agents for DevSecOps: Automating Secure Infrastructure, Delivery, and Incident Response](https://www.conf42.com/DevSecOps_2026_Deepanshu_Kukreja_agents_automation_incidentresponse) brings agents into the security side.
- Denis Ermakov's [Continuous Agentic Deployment: An Open-Source Framework for AI-Powered CI/CD Pipelines](https://www.conf42.com/Large_Language_Models_LLMs_2026_Denis_Ermakov_deployment_cicd_automation) shows a concrete framework.

[Watch Ajay Krishnan Prabhakaran's talk](https://www.conf42.com/DevOps_2025_Ajay_Krishnan_Prabhakaran_llms_devops_strategies)

[Watch the talk on YouTube](https://youtu.be/ZbfvIL-IiQc).

## Watch the talk

[Leveraging LLMs in DevOps](https://www.conf42.com/DevOps_2025_Ajay_Krishnan_Prabhakaran_llms_devops_strategies) at Conf42 DevOps 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

# Where generative AI fits in a cloud-native DevOps pipeline

Conf42 Blog, 2026-12-07. https://www.conf42.com/blog/devops2025/generative-ai-in-cloud-native-devops

In short: Sai Sandeep Ogety, PeopleCert DevOps Institute Ambassador, at Conf42 DevOps 2025 maps generative AI onto code, CI/CD, security, scaling and monitoring.

The quickest way to judge an AI-in-DevOps pitch is to ask which stage of the pipeline it touches and what a human stops doing. At Conf42 DevOps 2025, Sai Sandeep Ogety, DevOps Institute Ambassador at PeopleCert, answered that stage by stage for cloud-native teams, from code generation through CI/CD, security, resource scaling, observability and testing, and closed on the governance questions that come with it.

This is an introductory talk: a structured map rather than a case study, which makes it a good first watch for teams just starting the conversation.

## The pressures it is meant to relieve

Sai frames generative AI with familiar examples: ChatGPT for language tasks, GitHub Copilot for code, DALL-E for images. Then he lists four pressures in modern delivery that it can help with. Technology moves faster than developers can keep up, so contextual assistance helps. Applications keep getting more complex, so automation and error reduction matter. Cycles keep getting shorter, so faster testing and deployment give teams breathing room. And security and compliance demands keep growing.

He defines cloud-native DevOps as applications designed for the cloud, scalable, resilient and built on microservices, with planning, coding, testing, deployment and monitoring folded into one automated pipeline. AI's job is to make that pipeline adaptive as well as effective.

## Code and pipelines

The first two stages are the obvious ones. In code, Copilot-style assistants complete lines, generate whole functions from prompts and suggest refactors, which Sai argues reduces technical debt and frees developers to focus on business logic rather than wrestling with pipeline configuration.

In CI/CD he sees three gains: AI-generated tests for broader coverage and faster bug detection, deployment tooling that reads performance data to recommend scaling and rollout strategies, and predictive maintenance that flags issues before they become incidents.

## Security, scaling and observability

Security gets a section of its own: detecting unusual patterns in network traffic for faster threat response, vulnerability tools that scan code and suggest patches, and policy enforcement that catches risky configurations automatically.

On resources, AI predicts demand from an application's history, drives dynamic scaling to match real-time load, and surfaces cost insights.

The observability example is the one engineers will relate to most. After a production outage, instead of sitting down to write the whole root cause analysis by hand, a tool that has been watching the application can draft it from what it saw. Add anomaly detection that alerts teams before an issue lands and bottleneck detection with suggested fixes, and the on-call engineer has fewer blank pages to fill.

Testing closes the tour: generated test cases for coverage, automated execution for faster feedback, and predictive quality analysis to catch problems before production.

## The governance checklist

Sai ends on the part vendor decks usually skip: data privacy and regulatory compliance in how data is handled, mitigating bias so models do not produce discriminatory outcomes, and transparency in how AI models are built so teams can trust them and hold them accountable. None of it is optional once AI starts writing code and drafting incident reports.

## Who should watch

Teams and managers early in adopting AI across their delivery pipeline who want a stage-by-stage frame for the discussion, and anyone preparing a proposal that needs to cover security and governance as well as speed. Practitioners already running these tools will find it a high-level recap rather than new technique.

## Related Conf42 talks

- [Peter De Tender on Microsoft Copilot capabilities](https://www.conf42.com/Prompt_Engineering_2024_Peter_De_Tender_copilot_capabilities_microsoft) at Conf42 Prompt Engineering 2024.
- [Murali Mallina on a serverless generative AI platform](https://www.conf42.com/Platform_Engineering_2024_Murali_Mallina_serverless_genai_platform).
- [Indika Wimalasuriya on AIOps for resilience on AWS](https://www.conf42.com/DevSecOps_2024_Indika_Wimalasuriya_aiops_resilience_aws).

[Watch Sai Sandeep Ogety's talk](https://www.conf42.com/DevOps_2025_Sai_Sandeep_Ogety_ai_cloud_devops)

[Watch the talk on YouTube](https://youtu.be/yoYfwlkrZVc).

## Watch the talk

[Integrating Generative AI into Cloud-Native DevOps](https://www.conf42.com/DevOps_2025_Sai_Sandeep_Ogety_ai_cloud_devops) at Conf42 DevOps 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

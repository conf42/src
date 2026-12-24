# Infosys mined five years of build logs to let agents fix CI failures

Conf42 Blog, 2026-12-07. https://www.conf42.com/blog/devops2025/agents-fix-build-failures-at-infosys

In short: Rajeshwari Ganesan and Chidambaram Ganapathy Sundaram of Infosys at Conf42 DevOps 2025 on a multi-agent LLM system for build failures across 100 apps.

A red build is cheap once and expensive a thousand times a month. At Conf42 DevOps 2025, Rajeshwari Ganesan, distinguished technologist for ML/AI at Infosys, presented the multi-agent LLM system she and architect Chidambaram Ganapathy Sundaram built to diagnose and resolve build failures across roughly 100 internal enterprise applications. Measured from January to September 2024, average mean time to resolve dropped from four hours to 2.2.

It is an enterprise case study with real architecture diagrams, and the most transferable lesson is about evaluation, not agents.

## The goldmine was the logs

Before any model, the team had five years of build logs, about 500,000 of them, from applications running across 56 countries. They filtered out about 10,000 failure logs, stripped PII, studied the error distribution and turned the cleaned set into an evaluation dataset.

The analysis alone is worth hearing. Failure rates climbed once commits passed a certain size, and failures clustered late in the working day and on weekends. Finance applications had the highest failure rates among internal platforms, followed by developer productivity and HR tooling; by stack, Java led. The estate was deliberately messy: on-prem, cloud-native and hybrid, legacy and new, COTS products and containers.

## Prompts are perishable

The system evolved in steps. First, prompts over the logs with Azure OpenAI GPT-3.5. Then RAG for domain knowledge. Then GPT-4 and Anthropic's Claude, which forced a hard requirement: model swappability. The lesson Rajeshwari stresses is that a model change, even within the same family, can break your prompts. Their accuracy was 82 percent on GPT-3.5, improved on GPT-4, and dropped when they moved to the cheaper GPT-4o mini because the prompts no longer worked.

So they built three supporting pieces: an LLM hub to select and swap models (including your own fine-tuned small model, since frontier models can't be fine-tuned), prompt management with evaluations on every model change, and an evaluation chassis that runs automatically against the benchmark built from historic logs.

## Why agents, and which ones

Rajeshwari is careful about cost: agentic systems run several LLM calls where one used to do, so you need a reason. Hers is that DevOps is a partially observable domain, where you decide under uncertainty with incomplete data, and that calls for reasoning. Falling model prices and longer context windows made it viable.

The design has an orchestrator over four agents. The build agent has its own sub-agents: log analysis to extract failures, diagnosis to classify them (performance, security and so on), resolution to propose the fix from logs and artifacts, and notification. The agents call ordinary tools: SonarQube for static analysis, Git commit insights, Jira and Confluence for past fixes, and privacy masking for anything with PII.

## A judge is only as good as a solver

For evaluation they use LLM as a judge: a second model scores the first model's output and must give supporting evidence, not just a number. Citing a benchmark paper, she shows the same Claude model scoring differently as solver and as judge on a coding task, with the takeaway that a model's ability to judge solutions tracks its ability to solve the problem.

## The results, human ones included

Besides the MTTR drop, the team reports resolution quality up by about 30 percent and operating cost down 25 percent. The metric she calls out first, though, is team satisfaction: DevOps engineers who used to absorb repetitive escalations over Christmas and Thanksgiving were noticeably happier.

## Who should watch

Platform teams with a large, heterogeneous CI estate and a pile of historical logs they've never looked at, and anyone building agentic tooling who hasn't yet budgeted for prompt regression testing.

## Related Conf42 talks

- Chinmay Gaikwad's [Building Enterprise-ready CI/CD Pipelines using Agentic AI](https://www.conf42.com/DevOps_2026_Chinmay_Gaikwad_cicd_agentic_ai) takes agents further into the pipeline.
- Liran Yushinsky's [Who Judges the AI Agent? LLM-as-Judge for Testing Non-Deterministic Code Generation](https://www.conf42.com/AI_Agents_2026_Liran_Yushinsky_testing_judge_codegen) expands the judge idea.
- Hilik Paz's [How to evaluate your Evals?](https://www.conf42.com/Large_Language_Models_LLMs_2025_Hilik_Paz_evaluate_evals) asks whether your evaluation chassis can be trusted.

[Watch Rajeshwari Ganesan and Chidambaram Ganapathy Sundaram's talk](https://www.conf42.com/DevOps_2025_Rajeshwari_Ganesan_Chidambaram_Ganapathy_Sundaram_devsecops_automation_systems)

[Watch the talk on YouTube](https://youtu.be/ycJKJloxIxo).

## Watch the talk

[DevSecOps at Scale: Multi-Agent System for Automating Build Failures with LLMs in Large Enterprise IT Ecosystems](https://www.conf42.com/DevOps_2025_Rajeshwari_Ganesan_Chidambaram_Ganapathy_Sundaram_devsecops_automation_systems) at Conf42 DevOps 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

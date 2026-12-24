# AI in DevOps, from Copilot in the IDE to automatic rollbacks

Conf42 Blog, 2026-11-29. https://www.conf42.com/blog/ml2025/ai-in-devops-from-copilot-to-rollbacks

In short: Kowshik Sakinala at Conf42 Machine Learning 2025 surveys AI across DevOps, from coding assistants and predictive CI/CD to security and DORA metrics.

Kowshik Sakinala, a senior DevOps engineer, used his Conf42 Machine Learning 2025 talk to follow AI through the whole delivery lifecycle: the IDE, the CI/CD pipeline, the security scanners, the incident channel. His thesis is that DevOps plus AI moves teams from reacting to predicting, and that the engineer's job changes shape rather than disappearing.

## The assistant in the editor

He starts where most engineers first met AI at work: coding assistants. GitHub Copilot, Amazon CodeWhisperer and Tabnine complete whole functions, suggest names and fixes, write unit tests and docstrings, and adapt to a codebase's style over time. His Copilot example is small and relatable: start writing a CSV-processing function and it proposes error handling for malformed fields, along with the header parsing. He cites 30 to 50% faster development, smoother onboarding and less technical debt as the claimed upside, and pitches Copilot as a pair programmer and living documentation.

## Pipelines that see failure coming

The more interesting section is predictive pipeline management. By mining build histories, commit metadata and job patterns, models flag flaky tests and unstable branches, reorder jobs for speed, catch regressions before a merge to main and size resources to cut waste. Sakinala cites up to 40% faster pipelines and 20% fewer failed builds, plus a confidence score attached to every commit.

His worked example is Sigma Solve, an AI layer on top of CI/CD that analyses commits, test coverage and file volatility, scores each build from 0 to 100 for deployment readiness and routes high-risk builds to staging or QA. A build that resembles past bad builds gets a second look, which is what a good release manager already does by instinct.

## Security and the metrics that move

On security, the threats he lists are specific: secrets hard-coded in pull requests, overly permissive IAM policies, drift between Terraform and what is running in AWS, and anomalous service-to-service calls. AI's contribution is scanning patterns across large log volumes, clustering alerts to cut false positives, and suggesting remediations, with NLP summaries of incident reports and git hooks that enforce posture early.

He then ties it to DORA-style numbers reported by teams using AI in the pipeline: deployment frequency doubled, lead time for changes cut by 50%, change failure rate down 30%. Observability becomes action when the system links a latency spike to the commit that caused it and suggests rolling back or scaling up.

## Two industries, one theme

The finance examples focus on predicting overnight batch delays, flagging unusual API usage and unauthorised config changes, and generating audit trails from CI/CD metadata. The e-commerce ones are about milliseconds: forecasting traffic for cache preloading, catching slow queries, and automatically aborting a rollout of a new cart service if conversions drop just before a flash sale.

## Humans still own the trade-offs

His closing is sensible: AI takes test generation, alert prioritisation and summaries; people keep architecture, trade-offs, business logic and crisis communication. He sketches conversational DevOps, generated runbooks and self-tuning pipelines as the next step.

## Who should watch

Team leads and platform engineers who want a broad map of where AI already shows up in delivery, with figures to bring to a planning meeting. It is an overview, not a build guide, and the numbers are cited rather than measured on stage.

## Related Conf42 talks

- Michele Dodic and Francesco Sbaraglia (Accenture) on [AI-driven DevOps CI/CD pipelines](https://www.conf42.com/DevOps_2023_Michele_Dodic_Francesco_Sbaraglia_aidriven_devops_cicd_pipelines).
- Doug Sillars on [pairing with a chatbot to build DevOps automations](https://www.conf42.com/Cloud_Native_2023_Doug_Sillars_pairing_chatbot_building_devops_automations).
- Denis Ermakov on [an open-source framework for agentic CI/CD](https://www.conf42.com/Large_Language_Models_LLMs_2026_Denis_Ermakov_deployment_cicd_automation).

[Watch Kowshik Sakinala's talk](https://www.conf42.com/Machine_Learning_2025_Kowshik_Sakinala_synergistic_devops)

[Watch the talk on YouTube](https://youtu.be/WoKALf4eeRc).

## Watch the talk

[The Synergistic Impact of Artificial Intelligence on DevOps: Revolutionizing Software Development and Operations](https://www.conf42.com/Machine_Learning_2025_Kowshik_Sakinala_synergistic_devops) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

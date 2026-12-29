# Your Pipeline Has a New Committer: Securing AI Coding Agents in CI/CD

A talk at [Conf42 DevOps 2027](https://www.conf42.com/devops2027) by [Saravanan Manoharan](https://www.conf42.com/speaker_Saravanan_Manoharan) (Technical Leader @ Cisco), January 21 2027. Page: https://www.conf42.com/DevOps_2027_Saravanan_Manoharan_securing_agents_pipeline

## Abstract

AI coding agents no longer just suggest code in an editor. They open pull requests, run tests, fix failing builds, and increasingly run inside CI/CD pipelines themselves. Most teams give them the same credentials and permissions as a human developer or a deploy bot. A single prompt injection, hidden in an issue, a README, a dependency, or a tool response, can then turn a helpful agent into an insider with write access to your code and infrastructure.

This talk is a practical guide to running coding agents in pipelines safely, using controls DevOps teams already know:

- Identity: give each agent run its own short-lived, narrowly scoped credentials through OIDC federation, never a shared deploy token
- Isolation: run agent jobs in ephemeral, sandboxed runners with default-deny network egress, so injected instructions cannot send code or secrets out
- Guardrails on what matters most: block agents from changing workflow files, pipeline configuration, branch protection, and infrastructure code without human review
- Secrets hygiene: keep secrets out of the agent's environment and context entirely
- Detection: what a compromised or prompt-injected agent run looks like in pipeline logs and audit trails, and how to alert on it

You will leave with a reference pipeline design and a checklist you can apply to your own CI/CD before you give an agent the keys.

## How to cite this talk

Saravanan Manoharan, "Your Pipeline Has a New Committer: Securing AI Coding Agents in CI/CD", Conf42 DevOps 2027, January 21 2027. https://www.conf42.com/DevOps_2027_Saravanan_Manoharan_securing_agents_pipeline

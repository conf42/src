# Least Privilege for AI Agents: Delegation You Can Audit and Undo

A talk at [Conf42 DevOps 2027](https://www.conf42.com/devops2027) by [Michael Sosa](https://www.conf42.com/speaker_Michael_Sosa) (Cyber Officer @ U.S. Army), January 21 2027. Page: https://www.conf42.com/DevOps_2027_Michael_Sosa_least_privilege_agents

## Abstract

An agent that acts for a person holds delegated authority, often with standing access broader than any single task needs. This talk treats agents as identities to govern, not features to trust. It covers four practices: scoping tool and data access to the task, expiring that access, requiring a human approval step for high-impact actions, and keeping a log that reconstructs what the agent read and did.

It also covers the failure that makes these controls necessary: when an agent reads untrusted content and holds real permissions, hidden instructions can become actions in the owner's name, and models do not enforce a boundary between instructions and data. An NCSC blog post by the CTO for Architecture wrote that teams should rely on deterministic safeguards outside the model, and that prompt injection may remain a residual risk.

Examples come from public vulnerability reports and personal learning labs, not a production deployment. Attendees leave with five controls to require before an agent acts.

**Takeaways**

- Treat tool-using AI agents as delegated identities rather than trusted features
- Apply four practical controls: task-scoped permissions, expiring access, human approval for high-impact actions, and reconstruction-grade audit logs
- Recognize why prompt injection from untrusted content requires deterministic safeguards outside the model
- Leave with a five-control governance checklist to require before an agent acts

## How to cite this talk

Michael Sosa, "Least Privilege for AI Agents: Delegation You Can Audit and Undo", Conf42 DevOps 2027, January 21 2027. https://www.conf42.com/DevOps_2027_Michael_Sosa_least_privilege_agents

# When the Agent Ships It: Authority, Execution, and Reconstructable DevOps Change

A talk at [Conf42 DevOps 2027](https://www.conf42.com/devops2027) by [Keita Higaki](https://www.conf42.com/speaker_Keita_Higaki) (Senior Customer Solutions Engineer @ Sysdig), January 21 2027. Page: https://www.conf42.com/DevOps_2027_Keita_Higaki_agent_authority_execution

## Abstract

AI coding agents are entering DevOps workflows with credentials, shell access, MCP tools, and permission to change infrastructure. The security question is not only whether the model can be prompt-injected. It is what authority the agent held, where it executed, what it was allowed to change, and whether operators can reconstruct the action after the fact.

This talk argues that AI agent security is not a problem of model judgment, but of authority and execution design. Through a recorded demo, I will trace an agent from poisoned task context to a legitimate-looking infrastructure change, comparing instruction, tool call, policy verdict, runtime signal, cloud audit event, and Terraform drift. Every API call can succeed while the change is still wrong. I will show where the audit chain breaks, where correlation becomes ambiguous, and how narrowing authority by task, data range, and target can make the boundary crossing impossible before detection is needed.

Attendees will leave with a DevOps operating pattern: separate read, plan, apply, and irreversible operations; observe before enforcing; test silence with negative controls; and expand agent autonomy only when reconstructability improves.

## How to cite this talk

Keita Higaki, "When the Agent Ships It: Authority, Execution, and Reconstructable DevOps Change", Conf42 DevOps 2027, January 21 2027. https://www.conf42.com/DevOps_2027_Keita_Higaki_agent_authority_execution

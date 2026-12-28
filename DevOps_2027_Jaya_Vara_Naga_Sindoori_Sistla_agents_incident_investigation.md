# Building Trustworthy AI Agents for DevOps and Production Incident Investigation

A talk at [Conf42 DevOps 2027](https://www.conf42.com/devops2027) by [Jaya Vara Naga Sindoori Sistla](https://www.conf42.com/speaker_Jaya_Vara_Naga_Sindoori_Sistla) (Senior software Engineering Manager @ Cisco), January 21 2027. Page: https://www.conf42.com/DevOps_2027_Jaya_Vara_Naga_Sindoori_Sistla_agents_incident_investigation

## Abstract

Investigating production incidents often requires DevOps and SRE engineers to navigate metrics, logs, traces, and deployment changes while coordinating stakeholder communications. This fragmented process increases operational toil and makes timely, accurate decisions more challenging.

This session presents a practical framework for building AI agents that autonomously investigate production incidents without compromising system safety. It follows four investigation phases: identifying relevant signals, correlating operational data, reasoning from evidence, and explaining findings with supporting citations.

The talk examines the evolution from scripted playbooks to LLM-powered agents and documentation-grounded RAG systems. It explores a four-layer architecture covering context and memory, read-only tools, orchestration, and safety guardrails.

A key design principle is allowing agents to observe production systems without modifying them. The session covers credential isolation, fail-closed behavior, PII masking, secret redaction, product isolation, and code-enforced read-only access.

Attendees will also explore offline gold corpus testing, online claim-versus-evidence validation, and continuous monitoring of cost, latency, and evidence-backed answer rates. The session offers practical guidance for reducing operational toil, improving investigation traceability, and building trustworthy AI agents through incremental development and continuous validation.

## How to cite this talk

Jaya Vara Naga Sindoori Sistla, "Building Trustworthy AI Agents for DevOps and Production Incident Investigation", Conf42 DevOps 2027, January 21 2027. https://www.conf42.com/DevOps_2027_Jaya_Vara_Naga_Sindoori_Sistla_agents_incident_investigation

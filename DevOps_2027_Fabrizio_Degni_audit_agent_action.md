# Can You Audit That Agent Action? A DevOps Walkthrough with PALO, PolicyWatcher and OnToGraPh

A talk at [Conf42 DevOps 2027](https://www.conf42.com/devops2027) by [Fabrizio Degni](https://www.conf42.com/speaker_Fabrizio_Degni) (AI & Data Governance Manager @ Webuild), January 21 2027. Page: https://www.conf42.com/DevOps_2027_Fabrizio_Degni_audit_agent_action

## Abstract

A provider changes its AI data-use policy. Your automation detects the update. Should an agent act, open a review, or stop?

I’ll replay a local pilot built with three public projects. PolicyWatcher records the policy change and preserves both versions. OnToGraPh checks the signal against an explicit rule. When it matches, the PALO client reopens a case for human review. A second signal passes the input format check and goes on hold because it fails the semantic rule.

We’ll trace both outcomes back to the source version, the rule and the decision state. The rule checks the recorded signal against its inputs. The reviewer determines what the policy change means for the workflow and whether further authorization is needed. I’ll show where to place a human approval gate, what to log, and how to verify the resulting state after a tool call. Attendees get two cases to replay and a checklist they can adapt to their delivery pipelines and incident reviews.

## How to cite this talk

Fabrizio Degni, "Can You Audit That Agent Action? A DevOps Walkthrough with PALO, PolicyWatcher and OnToGraPh", Conf42 DevOps 2027, January 21 2027. https://www.conf42.com/DevOps_2027_Fabrizio_Degni_audit_agent_action

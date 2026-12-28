# How Autonomous Remediation Earns Execution Rights

A talk at [Conf42 DevOps 2027](https://www.conf42.com/devops2027) by [Nati Shalom](https://www.conf42.com/speaker_Nati_Shalom) (Co-founder & CTO @ DataAgent), January 21 2027. Page: https://www.conf42.com/DevOps_2027_Nati_Shalom_autonomous_remediation_rights

## Abstract

Most teams will let an AI agent diagnose an incident. Very few will let it change production. That is the right default, but it can't stay all or nothing. Otherwise every fix waits for a human, even the fifth time the same fault hits.

This talk shows a trust ladder for automated fixes, built on GitOps. Every fix lands as a commit in the GitOps repo, not a kubectl patch, so it's reviewed, versioned and reversible like any other change. Trust is earned per fault class, through verified successes. A fault class the system has never seen goes to a human as a pull request, with the evidence and a rollback plan. A class with a few verified fixes is still approved by a human, but shown as a repeat of a known-good fix, so the approval takes under a minute instead of fifteen. A class with five or more verified fixes merges on its own, and an engineer is notified.

Then we make the loop self-correcting. After each fix, the system checks three things: the change applied, the symptom stayed gone through the next load peak, and nothing else broke. If a check fails, it rolls the commit back, records what failed, and plans the next fix from that evidence. A failed attempt counts against the fault class, so trust can be lost as well as earned.

We walk through a Kubernetes memory fix that was stabilized about eleven seconds after detection, then verified through the next peak (947Mi against a 1.25Gi limit, no OOMKill). We close with the audit trail that gets these changes through change management.

## How to cite this talk

Nati Shalom, "How Autonomous Remediation Earns Execution Rights", Conf42 DevOps 2027, January 21 2027. https://www.conf42.com/DevOps_2027_Nati_Shalom_autonomous_remediation_rights

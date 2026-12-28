# Build Your Own Autonomous SRE: From OOMKill to GitOps Fix

A talk at [Conf42 DevOps 2027](https://www.conf42.com/devops2027) by [Anthony Critelli](https://www.conf42.com/speaker_Anthony_Critelli) (Solutions Engineer @ Data Agent), January 21 2027. Page: https://www.conf42.com/DevOps_2027_Anthony_Critelli_autonomous_sre_gitops

## Abstract

Incident volume has climbed for a decade, but on-call headcount hasn't. AI models are good at a large part of troubleshooting and diagnosis. This hands-on workshop finds out how far that goes using your own laptop and open-source tooling.

You stand up a Kubernetes cluster running a realistic demo application with kind, wire an open-source AI agent into it, break it on purpose, and watch the diagnosis land in Slack. Then you find what the agent can't see on its own, and close that gap. 

What you do:

1. Build the loop: a kind cluster, an open-source agent, the model of your choice, and a Slack webhook.
2. Break something for real: push an application past its memory limit until the Linux kernel OOMKills it.
3. Read the diagnosis: cause, fix and how to prevent the next one, in Slack, in under a minute, with nobody at the keyboard.
4. Watch it fail: start another scenario with a slow memory leak. Dashboards stay green, every pod reports healthy, and the agent says nothing. You'll see why and build an understanding of the context needed for truly autonomous operations.
5. Close the blind spot: add metric-driven detection and get paged about five minutes before the container dies.
6. Ship the fix the safe way: the fix lands as a pull request to a GitOps repo, reviewed and reversible, not a kubectl patch.

The workshop uses open-source tooling end-to-end. The tutorial repository and automation is also Apache 2.0 licensed.

## How to cite this talk

Anthony Critelli, "Build Your Own Autonomous SRE: From OOMKill to GitOps Fix", Conf42 DevOps 2027, January 21 2027. https://www.conf42.com/DevOps_2027_Anthony_Critelli_autonomous_sre_gitops

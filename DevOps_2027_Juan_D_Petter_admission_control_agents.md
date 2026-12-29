# Admission Control for Agents: What Your CI Agent Is Authorized to Do in Production

A talk at [Conf42 DevOps 2027](https://www.conf42.com/devops2027) by [Juan D. Petter](https://www.conf42.com/speaker_Juan_D_Petter) (Founder and AI Engineer @ ARF AI), January 21 2027. Page: https://www.conf42.com/DevOps_2027_Juan_D_Petter_admission_control_agents

## Abstract

DevOps teams are handing agents real authority: merging code, changing infrastructure, touching production data. This talk is about governing that authority before an incident teaches the lesson.

It covers a permission review method for agent systems: inventory every tool the agent can reach, classify actions by consequence, enforce policy deterministically in front of execution, and record every approval and refusal in a signed audit log.

A case study from an enterprise storage validation in a simulated ONTAP environment shows the boundary under attack, including an unmodeled delete action that was refused and logged.

The closing section gives DevOps teams patterns they can adopt this quarter: allowlists over denylists, human approval as a first class tool result, and refusals recorded with reasons.

## How to cite this talk

Juan D. Petter, "Admission Control for Agents: What Your CI Agent Is Authorized to Do in Production", Conf42 DevOps 2027, January 21 2027. https://www.conf42.com/DevOps_2027_Juan_D_Petter_admission_control_agents

# Attackers see one target where your tools see four layers

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/ce2021/risk-driven-security-fault-injection-cloud

In short: Kennedy Torkura (Mattermost) at Conf42 Chaos Engineering 2021 on risk-driven fault injection, a feedback loop for security chaos experiments in the cloud

Cloud-native security tools split the world into code, container, cluster and cloud, and each layer gets its own product. Kennedy Torkura, cloud security engineer at Mattermost, argued at [Conf42 Chaos Engineering 2021](https://www.conf42.com/Chaos_Engineering_2021_Kennedy_Torkura_fault_injection) that security chaos engineering is the layer that stitches them together, and that framing experiments in terms of risk is how you get security teams and management to say yes.

The talk draws on his PhD research at the Hasso Plattner Institute, so expect a framework and a research tool, CloudStrike, rather than a vendor pitch.

## How is security chaos engineering different?

Torkura starts from Aaron Rinehart's definition: identifying security control failures through proactive experimentation, to build confidence that the system can defend against malicious conditions in production. Classic chaos engineering targets availability with resiliency patterns such as timeouts, bulkheads and circuit breakers. The security version covers the whole CIA triad (confidentiality, integrity, availability) and tests the controls security already owns: preventive ones like firewalls, detective ones like intrusion detection, corrective ones like incident response. The goal is to find the blind spots those controls can't see.

He leans on Bruce Schneier's essay *A Plea for Simplicity* (complexity is the worst enemy of security) and on Gartner for the claim that 99% of attacks against cloud infrastructure will come down to user faults, mostly misconfiguration. His diagnosis is a knowledge gap plus thin tooling: people still hand-edit huge AWS IAM policies.

## Why do layered tools miss layered attacks?

Defence in depth for cloud native means security at the code, container, cluster and cloud layers. The tools follow that split (CSPM for the control plane, workload protection for containers, CASBs for on-premises-to-cloud traffic) and mostly don't talk to each other, so a human ends up correlating the outputs.

"Unfortunately, attackers still look at this as one single target," Torkura said at Conf42 Chaos Engineering 2021. An attacker can enter at any layer and move across the rest.

## What does the feedback loop look like?

His security chaos engineering feedback loop adapts the MAPE-K loop from autonomic computing:

- **Execute.** Define the aim and a hypothesis, set scope and intensity, coordinate with the responsible teams, and make sure you can roll back, for example from infrastructure as code in Git.
- **Monitor.** Watch logs, observability or traces in real time so you can stop an experiment that goes too far.
- **Analyse.** Rate the findings with the OWASP risk rating methodology: threat agents, attack vectors, the vulnerability, the failed control, technical and business impact.
- **Plan.** Feed vulnerability backlogs, threat modelling and awareness training, and write the hypothesis for the next round.
- **Knowledge.** Store every experiment report so it can drive CloudWatch alarms, CSPM rules or IAM Access Analyzer checks, ideally in a security data lake next to threat intelligence feeds.

## What does an experiment look like?

CloudStrike, the tool his team built, runs at chosen intensities such as 30%, 60% or 90%, and chains single actions into attack scenarios, because real attackers string steps together. One example: create a user called bob, list the buckets, pick a random one, create a malicious policy and attach it so bob gets access. Then ask the questions that matter: did your CSPM, or even plain CloudTrail, flag the new user? The malicious policy? How long did the notification take to reach a human?

The abstract adds that CloudStrike was evaluated against AWS and Google Cloud infrastructure; the talk itself stays on the method and the AWS example, and points to the team's papers for results.

## Who should watch

Cloud security engineers who own a CSPM and want to know whether it works, and chaos practitioners curious about the security side. It's a research talk: diagrams and a loop, no live demo.

## Related Conf42 talks

- Aaron Rinehart and David Lavezzo on [cyber chaos engineering](https://www.conf42.com/Chaos_Engineering_2021_Aaron_Rinehart_David_Lavezzo_cyber_chaos_engineering) at the same event.
- Swapnil Deshmukh on [shifting up the security feedback loop](https://www.conf42.com/Chaos_Engineering_2021_Swapnil_Deshmukh_shift_up_security_feedback_loop).
- Kennedy Torkura again on [defeating ransomware attacks](https://www.conf42.com/Chaos_Engineering_2022_Kennedy_Torkura_defeating_ransomware_attacks) at Conf42 Chaos Engineering 2022.

[Watch Kennedy Torkura's talk](https://www.conf42.com/Chaos_Engineering_2021_Kennedy_Torkura_fault_injection)

[Watch the talk on YouTube](https://youtu.be/B9_WBz4VJO8).

## Watch the talk

[Risk-Driven Fault Injection: Security Chaos Engineering for the Fast & Furious](https://www.conf42.com/Chaos_Engineering_2021_Kennedy_Torkura_fault_injection) at Conf42 Chaos Engineering 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

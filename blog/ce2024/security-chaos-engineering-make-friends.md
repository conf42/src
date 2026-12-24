# Your security stack is untested until you run the experiment

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/ce2024/security-chaos-engineering-make-friends

In short: David Lavezzo (Capital One) at Conf42 Chaos Engineering 2024 on proving security controls work with experiments, not vendor claims or incidents

Security teams buy a tool, tick the box and assume the box stays ticked. At Conf42 Chaos Engineering 2024, David Lavezzo, Director of Security Chaos Engineering at Capital One, makes the case for proving it instead: run safe, repeatable attack experiments against your own defences, record which layer saw what, and turn the result into a baseline you can measure drift against.

He has done security chaos engineering since 2017 and is a contributing author on the Security Chaos Engineering report and the book Security Chaos Engineering: Sustaining Resilience in Software and Systems. The talk is as funny as it is practical. He is also clear about what it is not: not red teaming and not a penetration test, but the groundwork you do before paying offensive teams to steal your lunch money.

## Why doesn't buying the tool answer the question?

Leadership hears about the next terrifying threat and asks: are we safe? The usual reply is that signatures and configurations are in place. That, Lavezzo says, does not answer the question. The answer should be that you modelled it, here are the results, and here is how gaps are tracked.

He points to the Verizon DBIR, which keeps naming misconfigurations rather than vulnerabilities as the leading cause of breaches, and to how hard the so-called basics really are: asset inventory, access control, backups you have actually restored, native controls such as Windows Defender Application Control that few teams manage well. "If you need to be certified to use a product or go through 40 plus hours of training, it's probably not well designed," David Lavezzo said at Conf42 Chaos Engineering 2024. Badly designed things fail, so you need to know how your tools work, whether they work, and whether they keep working.

Incidents are a poor way to find out. People are stressed, the bad thing has already happened, and a bad retrospective turns into blaming the human. His line on phishing is worth stealing: if one click ruins everything, the problem is the system, not the person who clicked.

## How does a security chaos experiment work?

Secure today does not mean secure tomorrow. Tuning, patching, reassigned people and changed priorities all alter how a system behaves after it was signed off. So the experiment has a familiar shape: a hypothesis (when X happens, the system responds with Y), an experiment with a stated purpose, evidence collection, and repeat, forever.

He distinguishes this from testing: "Testing implies a right or wrong answer, and we're not looking for right or wrong." The goal is new information for better decisions.

Practical advice for building experiments:

- Break down a real attack; The DFIR Report is a good source of adversary actions. Most adversaries end up looking alike: untrusted code executing.
- Start with what you control. The endpoint is usually easiest.
- Never use real malware. Use non-destructive stand-ins such as EICAR or Mimikatz. Please don't actually ransomware yourself.
- Expect layers. A single file download should leave two to four pieces of telemetry across the stack.

The output is a scorecard: attack stages mapped to MITRE ATT&CK techniques (staged download T1105, system discovery T1082, a modified scheduled task T1053, a POST beacon T1102) against firewall, IPS, IDS, web proxy, HIDS, app control, AV and EDR, each cell marked blocked, logged, alerted or missed. A payload blocked at the endpoint is not a win. It means every earlier layer let it through. Automate the experiment, and the baseline becomes a drift detector for every patch, tune or platform replacement.

## What about the friends?

The second half explains the title. The same data helps hunt teams validate analytics, architecture teams find duplicated tooling, operations check that critical alerts still fire, and product owners decide on renewals with evidence rather than a vendor's MITRE evaluation slide. It also makes you popular with audit, which he presents as a mixed blessing.

The compliance payoff is his best line: "It enables you to be compliant because you're secure, not secure because you're compliant." Instead of asking for the best AV money can buy, ask how to reduce the impact of a malicious actor in your environment.

His getting-started list: start small, target business goals, accept that not every miss is a gap to fix, be nice (nobody helps a mean person trace why something broke), and know that success means more work.

## Who should watch?

Security engineers, detection engineers and SREs who keep getting asked whether the security tools actually work. Anyone who has to defend a tooling budget will get a ready-made way to show value. The tone is irreverent throughout, half-human, half-ravioli AI art included.

## Related Conf42 talks

- Yury Niño and Jhonnatan Gil Chaves on [helping developers practise security chaos engineering](https://www.conf42.com/Chaos_Engineering_2021_Yury_Nino_Jhonnatan_Gil_Chaves_cloud_security_chaos_engineering) at Conf42 Chaos Engineering 2021.
- Yury Niño on [game days when the experiments are cyberattacks](https://www.conf42.com/Site_Reliability_Engineering_2020_Yury_Nino_security_chaos_engineering_gamedays__experiments__cybera) at Conf42 SRE 2020.
- Gabor Gerencser (Vodafone UK) on [chaos engineering war games](https://www.conf42.com/Chaos_Engineering_2024_Gabor_Gerencser_war_games), at the same event.

[Watch David Lavezzo's talk](https://www.conf42.com/Chaos_Engineering_2024_David_Lavezzo_security_fix_things)

[Watch the talk on YouTube](https://youtu.be/GLISEYuOwmI).

## Watch the talk

[Security Chaos Engineering: How to Fix Things (you didn't know were broken) and Make Friends While Doing It](https://www.conf42.com/Chaos_Engineering_2024_David_Lavezzo_security_fix_things) at Conf42 Chaos Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

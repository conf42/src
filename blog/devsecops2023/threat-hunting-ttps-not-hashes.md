# Hunt the attacker's habits, not their hashes

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/devsecops2023/threat-hunting-ttps-not-hashes

In short: Fulvio Colombrino (Deloitte) at Conf42 DevSecOps 2023 on TTP-based threat hunting that catches what the EDR and SIEM miss by default

Hashes and IPs are cheap for an attacker to change; how they work is not. At Conf42 DevSecOps 2023, [Fulvio Colombrino](https://www.conf42.com/DevSecOps_2023_Fulvio_Colombrino_detect_known_unknowns), Cyber Security Analyst at Deloitte and head of a threat hunting project for an international client, shows how his team built detections around tactics, techniques and procedures (TTPs), and caught a BITSAdmin abuse that neither the client's EDR nor its SIEM flagged out of the box.

## Why climb the pyramid of pain?

The talk is framed by David Bianco's pyramid of pain. At the bottom sit hashes and IP addresses, which Colombrino calls brittle: an attacker swaps them in minutes. At the top sit TTPs, which take more time to detect but force an adversary to change their whole approach once you can see their kill chain. He justifies the extra effort with a wine metaphor (he is Italian, so this is mandatory): a slightly better bottle, then cheese, then orange jam, each a small spend for a much better evening.

## Pandora sits between the tools and the infrastructure

The project, called Pandora (opening the box of known unknowns), was built with his colleague Niko Mkhatvari over roughly a year. It rests on three points: avoid a single point of failure by covering both the EDR and the SIEM, reduce dwell time, and assume breach so the hunting is proactive instead of only post-incident. Pandora does not replace EDR, SIEM, AV, proxy or PAM. It sits between them and the infrastructure, catching evasive techniques that slip past the commercial defaults.

## The workflow, borrowed from MITRE

The method follows MITRE's TTP-based hunting approach:

1. Build a threat model of the client, from several vendor reports rather than one, to reduce bias. Attackers have sector and technology preferences, so you start with the TTPs most likely to reach you.
2. Write abstract analytics: what would you need to see to raise an alert?
3. Check data requirements, then fill gaps: enable event logs, add sensors, fix misconfigurations that drop data you already have.
4. Write and baseline the rules, test them, deploy, hunt.

Baselining is the part he stresses most. Commercial EDRs and SIEMs are general by design, and every organisation has its own noise: GPO-driven daily routines, OS activity, short-lived outliers from new software, and admins doing things that look a lot like attacker behaviour. Tune for that up front or drown in false positives.

## A lab that looks like the victim

For testing they built three virtual machines: an EDR detonation box, a SIEM detonation box and a log collector, fenced off from the network. The detonation machines mimic the most common end-user device, because that is what gets infected first. "Because of course theory is something, but practice is another," Colombrino said at Conf42 DevSecOps 2023.

## The BITSAdmin case

The worked example covers two techniques that share one tool, BITSAdmin: Ingress Tool Transfer (T1105) and System Binary Proxy Execution (T1218). The analytics watch for the BITSAdmin process with flags like /addfile, /SetNotifyCmdLine or /Resume. The data source was Windows process creation, Event ID 4688, since the client did not run Sysmon, and even that needed a parsing fix in the SIEM before the queries worked. Replaying the techniques with Atomic Red Team, neither the EDR nor the SIEM detected them by default; with the custom rules, both did.

## What comes next?

His close: "techniques are not set in stone." Revisit rules as techniques evolve, work down the TTP list, and only start modelling whole APT kill chains once your defences are mature.

## Who should watch

SOC analysts and detection engineers starting a structured hunting programme. It is a short, methodical talk, light on tooling detail but with one concrete, reproducible example.

## Related Conf42 talks

- Christopher Van Der Made on [automating threat hunting workflows](https://www.conf42.com/DevSecOps_2021_Christopher_Van_Der_Made_automate_threat_hunting_workflows) at Conf42 DevSecOps 2021.
- Jagdsh Chand on [iterative threat modelling in agile teams](https://www.conf42.com/DevSecOps_2023_Jagdsh_Chand_iterative_threat_modelling_agile_development) at the same event.
- Darren Richardson on [threat modelling CI/CD environments](https://www.conf42.com/DevSecOps_2022_Darren_Richardson_threat_modelling_cicd_environments).

[Watch the talk on YouTube](https://youtu.be/qlP4kiwJt60).

## Watch the talk

[Detect known unknowns](https://www.conf42.com/DevSecOps_2023_Fulvio_Colombrino_detect_known_unknowns) at Conf42 DevSecOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

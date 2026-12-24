# Security is six jobs, and most of them aren't hacking

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/devsecops2023/security-is-six-domains-not-hacking

In short: Michal Davidson (Dell Technologies) at Conf42 DevSecOps 2023 on splitting security into domains for careers, hiring, diversity and holistic design

Michal Davidson, Software and Security Architect at Dell Technologies, argued at Conf42 DevSecOps 2023 that "security" is too broad a word to build a career, a job ad or a secure system around. Split it into domains (compliance, network security, monitoring, cryptography, security architecture and hacking), she says, and you get clearer career paths, better hiring, and fewer systems with one door bolted shut and a window wide open.

Davidson leads public cloud security for Dell's PowerFlex software-defined storage, lectures on cyber security, and started her career as a developer who knew nothing about security. That background drives the talk.

## Why does the single blob hurt?

Her first motivation is diversity. Fewer women work in security than in tech overall, and she thinks part of the reason is the image of the security expert as a hacker: the teenager in a basement who types for two minutes and is inside the bank. If that's the bar, plenty of capable people decide the field isn't for them. Her counter, which is the talk's thesis: "it is possible to become a security expert without necessarily knowing hacking," Davidson said at Conf42 DevSecOps 2023.

The second is hiring. Listings for "security engineer" or "security architect" share a title and describe entirely different skills. Naming the domain says what you actually need. The third is engineering: if a customer asks for federal compliance and all attention goes there, you get the padlocked door next to the open window. Holistic security means walking around the house and checking every domain.

She's explicit that her six are one way to cut it. Use five or ten if you like; the point is to cut it.

## What are the domains?

**Compliance.** FedRAMP, the US executive order, SOC 2/3, ISO 27001, DISA STIG, HIPAA, PCI DSS, GDPR. These are third-party standards, so they must be generic, which makes them process-heavy and unable to capture your system's specifics. Compliance usually makes a system more secure. It does not make it secure.

**Network security.** Classically perimeter, authentication (who?) and authorisation (what?). Cloud and zero trust added a constant third question: why is this identity doing this now? IAM, SSO and MFA now sit at the centre; data centre networks became VPCs and firewalls became security groups. Her caution: mutual TLS with the latest protocol is worthless if the private key behind the certificate can be stolen.

**Monitoring.** Anomaly detection, IDS and IPS, and much of what gets sold as cloud security (CNAPP, CSPM, CWPP). Unusually, the experts here often come from data science and machine learning, not security, which makes it a natural entry point for those backgrounds.

**Cryptography.** Her own way in, via smart cards. The maths behind it is accessible, and she recommends everyone in security learn the basics: symmetric vs asymmetric, encryption vs signing. Protocols like TLS make far more sense after that. Inside it sit embedded security (secure boot, trusted execution environments on phones under bring-your-own-device) and cryptanalysis, the fun cat-and-mouse part.

**Security architecture.** Security reviews and threat modelling, which she urges you to do as early as possible: a review at the end produces a list that gets postponed to the next release, while the same effort at the start changes the design. It also means designing security products from building blocks, and never rolling your own crypto.

**Hacking.** White-hat hacking, pen testing and reverse engineering. When she studied reverse engineering with tools like IDA and OllyDbg, the lesson was patience. She compares it to Sherlock piecing a shredded letter together: the film shows two minutes, the real job takes a week. The two-minute hack you see usually runs on someone else's long work.

## Who should watch

Engineers curious about moving into security who don't see themselves as hackers, and managers writing security job descriptions. She ends with free starting points: the Cryptography and Software Security courses on Coursera, Cybrary for pen testing, and the Medium blogs of Taimur Ijlal (Cloud Security Guy) and Prof. Bill Buchanan.

Related Conf42 talks:

- Tanya Janca on [DevSecOps being more than pipelines](https://www.conf42.com/DevSecOps_2023_Tanya_Janca_more_than_pipelines) at the same event.
- Jagdsh Chand on [iterative threat modelling in agile development](https://www.conf42.com/DevSecOps_2023_Jagdsh_Chand_iterative_threat_modelling_agile_development).
- Gordon Rudd on [cyber security career mapping](https://www.conf42.com/Golang_2021_Gordon_Rudd_306090dayplan_careerdevelopment_ciso_career_mapping_ciocareermapping_cyberse).

[Watch Michal Davidson's talk](https://www.conf42.com/DevSecOps_2023_Michal_Davidson_cybersecurity_security_domains)

[Watch the talk on YouTube](https://youtu.be/5v35b-JrVxM).

## Watch the talk

[CyberSecurity is too general: Why we need Security Domains](https://www.conf42.com/DevSecOps_2023_Michal_Davidson_cybersecurity_security_domains) at Conf42 DevSecOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

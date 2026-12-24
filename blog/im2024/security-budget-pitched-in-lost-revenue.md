# Pitch the security budget in lost revenue, not lateral movement

Conf42 Blog, 2026-12-09. https://www.conf42.com/blog/im2024/security-budget-pitched-in-lost-revenue

In short: Mikhail Baranov (ZFX) at Conf42 Incident Management 2024 on rebuilding a financial firm's security and pricing every risk in dollars for the board

The board does not care about lateral movement. It cares about a number with a dollar sign in front of it. At Conf42 Incident Management 2024, Mikhail Baranov, CyberSecurity Team Lead at ZFX, walks through a security overhaul at a global financial institution and the trick that got it funded: every finding from the risk assessment was translated into money, and the results were reported the same way, ending at over $90 million in avoided losses.

It is a war story told from the security lead's chair: assessment, strategy, two real incidents, lessons. If you have ever had a critical finding ignored because nobody in the room knew what it meant, this one is for you.

## What did the risk assessment find?

When he joined, the organisation handled billions of dollars in transactions a year with a framework he describes as inconsistent across regions. The assessment ran in five steps: network vulnerability scanning, penetration testing, security configuration audits, application security testing and an employee awareness evaluation.

The scans (Qualys and Acunetix) turned up over 1,200 vulnerabilities, including internet-facing systems on operating systems old enough to be out of support. Pen testers with Metasploit, Burp and Kali Linux confirmed the worst ones, and the exercise doubled as a rehearsal for the SOC: tracking what a real attacker's path looks like fed straight into its playbooks. The configuration audit found firewall rules that differed by region and allowed traffic nobody needed, and it was thorough to the point of comedy: the team even "assessed our Bluetooth mouse and keyboards and headphones" in the offices. Application testing with OWASP ZAP found cross-site scripting, weak authorisation on API calls inside the logged-in area and missing input validation on the onboarding form.

Then the humans. In the first phishing simulation, 35% of employees clicked the link and 10% typed their credentials into the fake login page.

## How do you get executives to care?

This is the part worth stealing. Baranov did not present 1,200 CVEs. He presented three numbers: potential losses above $500 million a year from breaches, fraud and downtime; regulatory fines of up to $50 million for failing standards such as SWIFT and PCI DSS; and a possible 15% drop in market share if clients lost trust. His advice on the language gap is blunt: "None of the business representatives within any department except technology do understand the risk of, for example, lateral movement."

## What did they actually build?

A fairly classic defence-in-depth stack, done consistently:

- **Segmentation:** VLANs and subnets by function and sensitivity, then microsegmentation with Illumio at the workload level, moving to a zero-trust model.
- **Detection:** ELK and Darktrace as the SIEM layer with machine learning on top, plus user and entity behaviour analytics, so an account pulling large volumes of data at odd hours gets flagged.
- **Endpoints:** EDR on every endpoint, no exceptions, wired into the SIEM with automatic isolation.
- **Identity:** MFA on all critical systems, single sign-on through Microsoft and Azure, and role-based access with reworked provisioning to stop privilege creep.
- **Response:** SOAR with containment scripts and playbooks mapped to the MITRE matrix.
- **Standards:** one central policy for all regions, aligned with ISO 27001 and SWIFT's Customer Security Programme.

Training was gamified, with badges at the end, and the regular simulations brought the phishing click rate from 35% down to 5%, held for more than three months.

## Did it work when it counted?

Two incidents. An APT group sent spear-phishing emails with zero-day attachments to a C-level employee, who clicked one. The SIEM had already flagged the unusual email pattern, threat intelligence caught the machine calling out to a bad-reputation IP, and SOAR quarantined the mail and isolated the device before damage was done. In the second, an employee downloaded ransomware from a fake messenger ad; EDR caught the abnormal file encryption on network shares, the endpoint was isolated and files came back from WORM backups. Zero data loss, no ransom, roughly $5 million in potential costs avoided.

Note the pattern in both: every layer worked except the first one, the person. That is his argument for keeping the training budget.

## What were the results?

He reports over $90 million in avoided losses, $8 million a year less in incident response costs through automation, $10 million a year saved on downtime and a 150% return on the security investment within two years, plus ISO 27001 certification, SWIFT CSP compliance and a 7% rise in customer retention. On the role of all that tooling, Baranov said at Conf42 Incident Management 2024: "Automation doesn't replace human expertise". It frees the team for the threats that need a human.

## Who should watch

Security leads who need to win budget, and SREs who share an on-call rota with a SOC. It is a broad tour rather than a close look at any one tool, and the dollar figures are the company's own estimates, presented without methodology.

## Related Conf42 talks

- Victor Onyenagubom on [incident response and cyber awareness](https://www.conf42.com/Incident_Management_2024_Victor_Onyenagubom_47_incident_cyber_awareness) at the same event.
- Samikya Reddy Balguri on [zero trust](https://www.conf42.com/Incident_Management_2024_Samikya_Reddy_Balguri_41_zero_trust_cyber), also at Conf42 Incident Management 2024.
- Kennedy Torkura on [defeating ransomware attacks](https://www.conf42.com/Chaos_Engineering_2022_Kennedy_Torkura_defeating_ransomware_attacks) at Conf42 Chaos Engineering 2022.

[Watch Mikhail Baranov's talk](https://www.conf42.com/Incident_Management_2024_Mikhail_Baranov_29_cybersecurity_costs_initiatives)

[Watch the talk on YouTube](https://youtu.be/vL9trJIS8eQ).

## Watch the talk

[The Financial Impact of Cybersecurity: How We Reduced Costs by Millions with Strategic Security Initiatives](https://www.conf42.com/Incident_Management_2024_Mikhail_Baranov_29_cybersecurity_costs_initiatives) at Conf42 Incident Management 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

# Security is everybody's job, including the people who build the platform

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/platform2024/cyber-awareness-for-platform-teams

In short: Victor Onyenagubom (Teesside University) at Conf42 Platform Engineering 2024 on building a security-aware culture in platform development teams

Your fridge has an IP address, and so does the attack surface it adds. At Conf42 Platform Engineering 2024, Victor Onyenagubom, Lecturer in Computing at Teesside University, makes the case that platform development teams need security awareness built into how they work, not bolted on by a separate team. His core message: "cyber security is everybody's business, not just the security team's business," Victor Onyenagubom said at Conf42 Platform Engineering 2024.

It is a broad, practical checklist, delivered like a lecture, and it covers both the technical controls and the culture that keeps people using them.

## Why now?

Attack vectors keep multiplying, from IoT cameras to smart fridge freezers, while businesses lean ever harder on technology. He points to the CrowdStrike outage, when a single failure grounded airport operations, as a reminder of how much now runs on software.

## What does secure by design mean for a platform team?

Security first, however fancy the thing you are building. Then testing before anything reaches production: a proper QA process, automated security tools, penetration testing where someone attacks your system to find where it is vulnerable, and static code analysis to catch bugs such as openings for SQL injection. He suggests getting penetration testers in regularly, for example every three months.

## Which technical controls does he list?

- **Input validation and password rules**: his example is a minimum of 15 characters with upper case, lower case and symbols for access to sensitive files.
- **Authentication and authorisation**: multi-factor authentication, so the person logging in is the person who should have access.
- **Encryption and least privilege**: confidentiality and integrity from the CIA triad, with access on a need-to-know basis.
- **Secure logging and monitoring**: who accessed what, and when. After an attack, those logs are your investigation.
- **Network security and segmentation**: firewalls are non-negotiable, inside the network as well as at the edge, plus a secure VPN so remote workers connect without exposing core systems. For detection and threat intelligence he mentions tools such as IBM QRadar, Qualys, Darktrace and Microsoft Defender, and says to pick what fits your budget.
- **Physical security and backups**: barriers and cameras for data centres, and backups that survive a fire.

Continuous monitoring matters because attackers do not sleep. Tools throw false positives, so check the logs before dismissing an alert, and escalate anything unusual to your line manager.

## How do you make people care?

This is the culture half of the talk. Awareness training should be regular, not a one-off at onboarding, and should cover the everyday habits that stop staff becoming the attack vector through social engineering: a clean desk policy, regular password changes, keeping work details off personal social media. Encourage openness so people speak up when something looks wrong; "It could be the difference between you being cyber safe and you being cyber attacked." Reward the team's security champions, with recognition or a gift, so everyone sees good behaviour noticed.

Have a written incident response plan covering before, during and after an incident, with a dedicated team, in-house or outsourced, so the same attack does not land twice. And make practice fun: threat modelling, simulations of real-world scenarios, quizzes and security games.

## Who should watch

Platform and development team leads who want a one-stop checklist to compare against what their team actually does. Security engineers will know the material; the value is in the framing for people who do not think of security as their job.

## Related Conf42 talks

- Victor Onyenagubom on [cyber awareness in incident management](https://www.conf42.com/Incident_Management_2024_Victor_Onyenagubom_47_incident_cyber_awareness) at Conf42 Incident Management 2024.
- Nkorom Ezekiel on [cyber awareness for small enterprises](https://www.conf42.com/Rustlang_2024_Nkorom_Ezekiel_cyber_awareness_small_enterprises) at Conf42 Rustlang 2024.
- Gaurav Mittal on [email attachment security](https://www.conf42.com/Platform_Engineering_2024_Gaurav_Mittal_email_attachment_security) at the same event.

[Watch Victor Onyenagubom's talk](https://www.conf42.com/Platform_Engineering_2024_Victor_Onyenagubom_cyberawareness_development_teams)

[Watch the talk on YouTube](https://youtu.be/hDrlsZSAiHg).

## Watch the talk

[Beyond the Code: Building Cyber-Awareness in Platform Development Teams](https://www.conf42.com/Platform_Engineering_2024_Victor_Onyenagubom_cyberawareness_development_teams) at Conf42 Platform Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

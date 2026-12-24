# Threat modelling that fits in a 15-minute backlog refinement

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/devsecops2023/threat-modelling-in-backlog-refinement

In short: Jagdsh Chand (Thoughtworks) at Conf42 DevSecOps 2023 on iterative threat modelling with STRIDE and DREAD inside agile ceremonies

Threat modelling has a reputation as a week-long workshop run by security specialists, ideally after the architecture can no longer change. At Conf42 DevSecOps 2023, [Jagdsh Chand](https://www.conf42.com/DevSecOps_2023_Jagdsh_Chand_iterative_threat_modelling_agile_development), Lead Consultant at Thoughtworks, shows the five-step agile version his colleagues refined across Thoughtworks teams, worked through on OWASP Juice Shop, and argues it can run in roughly 15 minutes of every backlog refinement once the team has done it once.

## Why the traditional version fails

Classic threat modelling is done by security people with little developer involvement, which breeds three misconceptions. That pen tests and code reviews cover it: they find bugs, but "Threat modeling will uncover design flaws which cannot be identified by these techniques." That it can wait until after delivery, by which point a foundational flaw means rewriting the architecture. And that it is too complex and slow. Agile threat modelling answers with a defensive mindset inside the dev team, a collaborative approach each team can tailor, awareness of business impact beyond the team's bubble, and an exercise small enough to repeat any time.

## Five questions, one guinea pig

The steps are five questions: what do we want to accomplish, what are we building, what can go wrong, what are we going to do about it, and did we do a good job. Before step one, set a security objective built on the CIA triad. For Juice Shop (OWASP's deliberately insecure online juice store) that becomes four goals: protect the shop's reputation and sales, reduce breaches of customer PII, reduce malicious alteration leading to financial loss, and keep the shop available.

**Scope** small: a new security-sensitive feature like login or checkout, one microservice and its collaborators, a high-level pass for security tech debt, or the delivery pipeline itself. Too much scope means no findings in the time you have. The demo scopes one user story, customer login.

**Represent** it as a data flow diagram with entry points, assets and trust boundaries. Here: the front end redirects to an external identity provider, the Node.js backend validates the auth code and stores the token in the session.

## Evil brainstorming with STRIDE

Then everyone, product owners included, puts on the attacker's hat. Chand compares PASTA, attack trees and VAST, then picks timeboxed STRIDE as the developer-focused option: spoofing, tampering, repudiation, information disclosure, denial of service, elevation of privilege, each with key concepts and prompting questions. Can someone brute force the login or use a known-compromised password? Can an attacker delete logs? Do error messages leak your database version? The rule is to stay out of rabbit holes "and focus on quantity over quality."

On the login flow that yields no logging of unauthorised attempts, brute force, DDoS, input tampering, no strong password policy, unauthenticated APIs and customer details stored in a JWT.

## Prioritise with DREAD, then write tickets

Rank threats by DREAD (damage, reproducibility, exploitability, affected users, discoverability) against the security objective. DDoS comes first because it hits availability directly; weak password configuration second, because it is easily reproduced with off-the-shelf tools and leads to a PII breach.

Mitigations become backlog items, never spreadsheet rows or emails: a definition of done requiring all APIs to be authenticated, an acceptance criterion rejecting malicious IPs, a tech debt story for password strength, an epic for logging unauthorised entries, and a spike to check whether customer data in the JWT is a real problem. The other anti-pattern: picking the easy mitigation first. The riskiest threat goes first, even if its fix is hard.

## Making it iterative

Step five reflects on scope, tools and findings, and tweaks the next round. The first full session takes about an hour; after that it rides along in backlog refinement at roughly 15 minutes. In person, print the cue cards and use a whiteboard; remote, use any whiteboard tool, and save the artefacts digitally either way. The parting line: "You don't need to be a security engineer or expert to run a threat model."

## Who should watch

Agile teams with no dedicated security engineer, and AppSec people looking for a format developers will actually repeat. It is a clear, structured walkthrough with a realistic example, light on jokes but heavy on reusable checklists.

## Related Conf42 talks

- Darren Richardson on [threat modelling CI/CD environments](https://www.conf42.com/DevSecOps_2022_Darren_Richardson_threat_modelling_cicd_environments) at Conf42 DevSecOps 2022.
- Krishna Chaitanya Rudraraju on [threat modeling for developers](https://www.conf42.com/DevOps_2025_Krishna_Chaitanya_Rudraraju_threat_modeling_developers) at Conf42 DevOps 2025.
- Fulvio Colombrino on [TTP-based threat hunting](https://www.conf42.com/DevSecOps_2023_Fulvio_Colombrino_detect_known_unknowns) at the same event.

[Watch the talk on YouTube](https://youtu.be/3s1dMZDzQVM).

## Watch the talk

[Iterative Threat Modelling: Enhancing Security in Agile Development](https://www.conf42.com/DevSecOps_2023_Jagdsh_Chand_iterative_threat_modelling_agile_development) at Conf42 DevSecOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

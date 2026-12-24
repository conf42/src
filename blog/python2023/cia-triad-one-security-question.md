# Swap the vulnerability checklist for one question about the CIA triad

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/python2023/cia-triad-one-security-question

In short: Wiktoria Dalach at Conf42 Python 2023 on replacing endless threat lists with one design-phase question - how can the CIA of this project be broken?

You can't memorise every vulnerability, and Wiktoria Dalach says you don't have to. At Conf42 Python 2023, the backend engineer turned security engineer argued that one question, asked at design time, does more for a product team than any checklist: how can the confidentiality, integrity and availability of this project be broken?

It's a short talk, under 20 minutes, and it is aimed at developers, product managers and designers rather than security specialists. That's the point.

## Why does the security review always land in the last sprint?

Dalach opens with a scene most engineers have lived through. Monday of the final sprint: two bugs left, docs to finish, release in sight. Tuesday: the engineering manager asks for a quick security review before shipping. The review asks about the unfinished documentation, and the two bugs become a swarm. The retro agrees this was a terrible idea, and the next project repeats it.

Having moved from roughly a decade of backend work to her company's security team, she saw the same organisation from both sides. As an engineer she was a peer; as a security engineer she was suddenly the stakeholder with questions, the one blocking things. Her diagnosis has two parts. Product people treat security as purely an engineering problem, while engineers, busy scoping an achievable MVP, file security features under nice-to-have, where they stay. And security itself is an ocean: application, cloud and infrastructure security, vulnerabilities, threats and an acronym soup. In her first six months on the team she was googling three to ten acronyms a day.

## Infinite threats, three buckets

The hopeful part is the CIA triad. There's an infinite number of threats, new library vulnerabilities every week, but every one of them breaks one of three properties:

- **Confidentiality**: secrets stay secret.
- **Integrity**: you get what you expect, and your data isn't lost or tampered with.
- **Availability**: you can always reach the information, at 10pm or 3am.

Instead of walking a list of known vulnerabilities and ticking off the ones you don't have, you step back and ask the single question. "It's so powerful because it works for everything," Wiktoria Dalach said at Conf42 Python 2023. Backend, frontend, mobile, cloud or not, junior or director, product manager or designer, the question still applies.

## What the follow-up questions look like

Answering it means digging into each bucket with questions specific to your project. Her examples:

- Confidentiality: who can see this resource? How do we store credentials? Do we log sensitive data?
- Integrity: who can create, update and remove a resource? What happens when malicious data comes in through a form? Is the input sanitised? Are we protected against XSS?
- Availability: is this endpoint rate limited? What happens when an external product is down? How long does this database migration take?

She makes a special plea for the third bucket, because developers hear the word availability and mentally hand it to the infrastructure team. But every library and SaaS you add is a dependency. Her example is the feature flag service: if it goes down, does your whole product go down with it? "Don't skip it when you do this CIA questioning with your team," she said.

## Shift left by editing a template

The timing is where the triad pays off. Her version of shift left: the development lifecycle is really a timeline (analyse, design, develop, test, maintain, then on to the next project), and the last-minute review sits at the expensive right-hand end. In design, a change means editing a document or a diagram. Just before release, it means rework, stress and a slipped date; after release, worse.

Her implementation advice is refreshingly low-tech. Present the triad to your peers, discuss it with your team, invite the security team into design discussions, and make it part of the process, because "Security cannot be just an ad hoc action." The cheapest lever: add a CIA section to your doc templates, whether solution briefs, enhancement proposals or RFCs, asking how the new feature could break each of the three. Run that discussion with frontend engineers, designers and product in the room, not just the backend folks; the goal is a compromise between business and security that everyone understood before the first line of code.

## Who should watch

Developers and product people who find security overwhelming, and tech leads who keep losing the last sprint to a surprise review. Security engineers already fluent in threat modelling will know the material, but may borrow her framing for their next internal pitch. It's an intro, and a good one.

## Related Conf42 talks

- Jagdsh Chand on [iterative threat modelling in agile development](https://www.conf42.com/DevSecOps_2023_Jagdsh_Chand_iterative_threat_modelling_agile_development) at Conf42 DevSecOps 2023.
- Krishna Chaitanya Rudraraju on [threat modeling for developers](https://www.conf42.com/DevOps_2025_Krishna_Chaitanya_Rudraraju_threat_modeling_developers) at Conf42 DevOps 2025.
- Darren Richardson on [threat modelling CI/CD environments](https://www.conf42.com/DevSecOps_2022_Darren_Richardson_threat_modelling_cicd_environments) at Conf42 DevSecOps 2022.

[Watch Wiktoria Dalach's talk](https://www.conf42.com/Python_2023_Wiktoria_Dalach_great_security_one_question_away)

[Watch the talk on YouTube](https://youtu.be/Q1NF_vC2m1w).

## Watch the talk

[Great Security Is One Question Away](https://www.conf42.com/Python_2023_Wiktoria_Dalach_great_security_one_question_away) at Conf42 Python 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

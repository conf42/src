# No team wants your platform capability? You're building the wrong thing

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/devsecops2022/platforms-need-launching-customers

In short: Geert-Hinke Addink (Qxperts) and Hylke Stapersma (Nationale-Nederlanden) at Conf42 DevSecOps 2022 on building an internal platform teams adopt willingly

An internal platform that has to be forced on teams has already lost. Geert-Hinke Addink, product owner at Qxperts, and Hylke Stapersma, product owner for the CDaaS platform and pipeline enablement at Dutch insurer Nationale-Nederlanden, used their Conf42 DevSecOps 2022 talk to share what building continuous delivery platforms in a large, regulated, federated enterprise taught them: build trust before building features, find a launching customer for every capability, and measure whether people are actually happy.

The subtitle on their opening slide sets the tone: a tale of beautiful vistas and open sewers. It is a lessons-learned talk, light on tooling and heavy on organisational reality.

## Why is platform engineering hard in a big enterprise?

Their setting will be familiar to anyone in banking or insurance: a federated organisation with many internal customers, regulation from the financial sector and privacy rules, centralised IT run as a cost centre (with a whiff of ivory tower), and limited speed of innovation.

The dream is frictionless delivery of business value. They use curling as the picture: the platform team sweeps so the stone slides across the ice with almost no resistance. The reality is a priority paradox, where everything is a priority because everyone has their own yearly goals, plus existing investment in tools, a transformation that has to happen while the shop is open, and real difficulty working out who the customer even is. The loudest teams are not the only users; security, compliance and architects are customers too. And smart teams have usually built their own workarounds, which deserve respect rather than demolition.

## Seduce, don't force

The rainbows-and-unicorns half is product thinking applied to a platform. Be customer centric, treat users as partners, and win adoption rather than mandating it. Balance opinionated requests against the underlying problem, and urgent asks against the long-term vision. Find the value proposition unique to your context: for a startup that may be speed, for a regulated company it may be security and compliance delivered as a service. Focus on capabilities, not tools, because everyone thinks their favourite tool is the best one.

Self-service is what lets a platform scale without the platform team becoming the bottleneck, and waiting times are the enemy. Their supermarket line: you get annoyed waiting a minute at the checkout, so imagine waiting four weeks for a new project to be available on a platform.

## Lessons from the trenches

The first lesson surprised one of them: he expected to earn trust by shipping capabilities, but relationships mattered more. Talk to people, explain the vision, and accept it takes a long time. Find the people who actually influence the organisation, who are often quieter than the vocal teams. Pace change to the organisation; for a new compliance check, educate teams and give them a help channel rather than blocking pipelines overnight, or you become a platform of frustration.

Then deliver small and often, each capability with at least one launching customer. "If you can't find a team that is willing to use your capability, you're probably building the wrong stuff," Geert-Hinke Addink said at Conf42 DevSecOps 2022. The launching customer is a partner, not the boss of the roadmap; the platform team plays devil's advocate for every other user. And staff the team with people who love hard problems.

Their design principles: a strong authorisation model as the foundation, built to evolve as tools get replaced; fewer touchpoints through event-driven automation that works beside the tools people already use; working standards that balance simplicity with compatibility; and don't fix things that work.

## Community and the complexity diet

They push one chat channel for all platform questions, and ask people who DM a question to repost it there so others learn too. A question asked over and over is a signal about your docs or the experience, not an annoyance. Platform teams should eat complexity so feature teams can focus on core rather than context, ideally until the platform is like electricity from a socket. Silence can be a good sign, if your other metrics show people are using it.

## What do they measure?

Two kinds of metrics. From the system: start simple (users, projects), then move to DORA metrics, software delivery performance and instrumentation of how capabilities are used. From the people: start with a coffee and a chat, then customer engagement and Net Promoter Score, because promoters are how a platform spreads in an organisation too big to reach everyone yourself.

## Who should watch

Platform product owners and leads in large or regulated companies, especially early in a build. Startups with one platform team of three can take the principles and skip the politics.

## Related Conf42 talks

- Caio Medeiros Pinto on [practices for smooth platform engineering adoption](https://www.conf42.com/Platform_Engineering_2023_Caio_Medeiros_Pinto_3_practices_to_ensure_a_smooth_platform_engineering_ad) at Conf42 Platform Engineering 2023.
- Cansu Kavili Ornek and Val Yonchev on [platform engineering topologies and principles](https://www.conf42.com/Platform_Engineering_2024_Cansu_Kavili_Ornek_Val_Yonchev_topologies_principles_engineering).
- Ben Conrad and Gerald Benischke on [securing digital services at HMRC](https://www.conf42.com/DevSecOps_2022_Ben_Conrad_Gerald_Benischke_securing_digital_services_hmrc_digital).

[Watch Geert-Hinke Addink and Hylke Stapersma's talk](https://www.conf42.com/DevSecOps_2022_GeertHinke_Addink_Hylke_Stapersma_building_engineering_platform_trenches)

[Watch the talk on YouTube](https://youtu.be/BjVIyVr3fVY).

## Watch the talk

[Building an engineering platform from the trenches](https://www.conf42.com/DevSecOps_2022_GeertHinke_Addink_Hylke_Stapersma_building_engineering_platform_trenches) at Conf42 DevSecOps 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

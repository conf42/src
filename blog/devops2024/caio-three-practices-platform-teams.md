# Platform teams fail when they don't use their own platform

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/devops2024/caio-three-practices-platform-teams

In short: Caio Medeiros Pinto (Citi) at Conf42 DevOps 2024 on three practices for platform team adoption - customer-centric leads, dogfooding and home-grown champions

A platform team that doesn't run its own workloads on its own platform is guessing. At Conf42 DevOps 2024, Caio Medeiros Pinto, DevOps & EE Lead at Citi, argues that platform engineering adoption comes down to three practices: a lead who treats stream-aligned teams as customers, a team that eats its own cooking, and champions grown in-house instead of hired at market rates.

It is a people-and-process talk, not a tooling one. He draws on leading a platform team that ran a DevOps toolchain (versioning, builds, deploys, scanning, test automation) for the product teams around it.

## Why do DevOps adoptions need a platform team at all?

He opens with the first line of *The DevOps Handbook* (Gene Kim, John Willis, Patrick Debois, Nicole Forsgren): product owners, developers, QA, IT ops and infosec working together without silos. The catch is that each of those roles brings its own tools. Without aligned management, teams pick different platforms for the same job. He has seen one company where one team built on Jenkins and another on Travis CI, so neither could share fixes or lessons.

Platform engineering, as Team Topologies by Matthew Skelton and Manuel Pais frames it, puts an internal team in charge of that toolchain as a product: templates, golden paths, and platforms kept reliable and stable. He lists three payoffs: standardisation with boundaries rather than removed freedom, lower cognitive load (you no longer need to hire product engineers who can also babysit a CI server), and fewer blockers in the delivery lifecycle. Without it, someone on the product team ends up restarting the Jenkins instance or tending the Kubernetes and Grafana stack instead of building the product.

## Why is the adoption hard?

Three challenges. Lack of time against rising demand: everyone is busy, and the moment one team succeeds with the platform, every manager wants it, which means more users, more doubts and more requests. Ways of working: teams arrive with their own habits and toolchains from previous jobs, plus compliance flows, overly specific requirements and, in globally distributed teams, language barriers. And keeping the platform team engaged, because cognitive load and burnout hit them too.

## Practice 1: lead like the stream-aligned teams are customers

Each platform team needs a lead with a design thinking mindset who identifies the internal customers, learns their real objectives and lets those set priorities. Two companies building the same kind of platform will find different needs. His concrete tools: empathy maps, proto-personas and user personas, made visible to the whole team.

## Practice 2: practice what you preach

This is the one with teeth. He has seen platform teams that did not use their own platform, and it was a mess because they did not know what was really happening in production. His fix: shared metrics to track whether the team actually uses the platform, internal and external usability testing before a release, showcases and demo days, and lightning talks to spread the knowledge.

## Practice 3: don't search for experts, form them

A platform is never one tool. His slide shows Kibana, Kubernetes and Grafana, each owned by someone. Everyone on the team is T-shaped: general knowledge across the whole toolbox, plus one platform they own, with its documentation, configuration and bugs. Experts on the market are expensive; formed ones stay. Career paths aligned to team needs, certification and training paths, game days and chaos engineering sessions where the team breaks the platform on purpose, and a calendar of tech talks led by the champions.

"So the knowledge needed to manage all these platforms is crazy, right?" Caio Medeiros Pinto said at Conf42 DevOps 2024, which is as honest a job description for a platform team as any.

## Who should watch

Engineering managers and leads about to stand up a platform team, or running one that adoption has stalled on. If you want Backstage plugins or Terraform modules, this is the wrong talk; it is about the team. His own further reading: Manuel Pais on platform as a product, Mallory Haigh's *DevOps ain't dead but... we gotta talk*, Puppet's State of DevOps Report 2023, Lucas Galante's nine steps to platform engineering hell, and Nicki Watt on people, process and platform.

## Related Conf42 talks

- Gal Bashan on [platform engineering as a product](https://www.conf42.com/DevOps_2023_Gal_Bashan_platform_engineering_product) at Conf42 DevOps 2023.
- Serg Hospodarets on [platform engineering](https://www.conf42.com/DevOps_2023_Serg_Hospodarets_platform_engineering) at Conf42 DevOps 2023.
- Leo Diaz Longhi on [GitHub as a platform engineering platform](https://www.conf42.com/DevOps_2024_Leo_Diaz_Longhi_github_platform_engineering) at the same event.

[Watch Caio Medeiros Pinto's talk](https://www.conf42.com/DevOps_2024_Caio_Medeiros_Pinto_smooth_platform_engineering_adoption)

[Watch the talk on YouTube](https://youtu.be/pjwmSKQpV5g).

## Watch the talk

[3 Practices to Ensure a Smooth Platform Engineering Adoption](https://www.conf42.com/DevOps_2024_Caio_Medeiros_Pinto_smooth_platform_engineering_adoption) at Conf42 DevOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

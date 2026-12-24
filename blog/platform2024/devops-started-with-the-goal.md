# DevOps started in a 1980s factory novel, not at DevOpsDays 2009

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/platform2024/devops-started-with-the-goal

In short: Justin Reock (Cortex) at Conf42 Platform Engineering 2024 on how the theory of constraints, open source and 12-factor led to platform engineering

The word DevOps dates to Patrick Debois and DevOpsDays Belgium in 2009, but the thinking behind it is older than most of the people who practise it. At Conf42 Platform Engineering 2024, Justin Reock, Head of DevRel at Cortex, traces platform engineering back through the 12-factor app and open source to Eliyahu Goldratt's theory of constraints, and arrives at a blunt economic claim: in a software business the only thing worth optimising is the time from keyboard to revenue.

This is the third version of a talk that used to be called DevOps, 12-factor and open source. The history is the fun part; the argument underneath it is what makes it useful.

## Why does a physicist's business novel matter to DevOps?

Reock starts with the rallying cry: "it's no longer the big beating the small. But the fast beating the slow." That is a statement about throughput, and throughput is the vocabulary of Goldratt, the physicist who mapped the mechanics of machines onto how organisations flow. His vehicle was The Goal, a page-turning novel about a manufacturing VP rescued by a change agent who teaches the theory of constraints. If that plot sounds familiar, it should: Reock notes that Gene Kim will be the first to tell you The Phoenix Project is The Goal retold through DevOps.

The theory describes any machine with three parts: cost, inventory and throughput. Map them onto software and, in Reock's words at Conf42 Platform Engineering 2024, "cost is still cost. Inventory is code and throughput is money."

## Throughput beats cost cutting

The shift Goldratt asked for is to stop treating cost as the thing to optimise. Reock applies that directly to the layoffs of recent years: cost cuts without a plan to protect throughput tend to fail over the long run, through brain drain and the rehiring that follows when a company has cut too deep.

If code is inventory, then everything between writing it and shipping it is waste. Reock remembers copying a jar onto a disk and walking it to another department, which tested it on a system that matched production by luck, if at all, with weeks between commit and market. And inventory rots while it waits. Dependencies age and vulnerabilities land, pulling engineers off the work in flight. Continuous improvement is how you outrun that entropy, and it matters less what you improve than that you keep improving something. The DevOps conveyor belt and the deployment-frequency DORA metric fall straight out of it.

## Pythagoras versus Newton

Why is so much of the modern platform open source? Reock answers with a parable. Pythagoras taught geometry, the knowledge behind water and housing, to a closed inner circle in Croton; outsiders were shut out, a nobleman called Cylon turned on the school, Pythagoras died in exile and we still cannot say which work was his. Newton published the Principia for anyone to use. Florentine workshops and Parisian salons ran on the same openness. Imagine running a cloud on a closed, licensed TCP, he says, and nothing we have would work.

## The 12 factors are friction reduction

Portable infrastructure asks you to write code differently, and the 12-factor app from the Heroku folks is his framework for it. He does not claim every successful deployment is fully 12-factor, only that the relationship is inverse: "the less 12 factor it is, the more friction, the more tech debt, the more toil you should expect."

He walks the list with the reasoning attached: one codebase, many deploys, so it can trigger any pipeline; explicit, isolated dependencies; config in environment variables because every POSIX system has them; backing services as attached resources; separate build and run; stateless processes; port binding because TCP is universal; scale through the process model; disposable services with fast start and graceful shutdown; dev/prod parity, the problem Docker quietly solved; logs as event streams pushed to an aggregator, so admins never log into five layers of abstraction; and admin tasks as one-off processes.

## Then the freedom turned into sprawl

All that portability over-indexed on velocity. Most companies, he says, now track monoliths and microservices across silos in spreadsheets and Confluence pages, lagging systems of record that nobody updates, so nobody knows who owns what or what depends on what. His proposed next layer is the internal developer portal, as Cortex and Backstage build it: a real-time, continuously updated system of record that every engineer can reach and that aligns standards, ownership and service quality. He frames it as moving a platform from orchestration to choreography.

## Who should watch

Anyone who has to explain to leadership why platform work pays, since the cost-inventory-throughput mapping is a ready-made slide. Note that Reock works for an internal developer portal vendor, and the last few minutes make that pitch, ending with an invitation to Cortex's in-person conference on developer portals. The history and the 12-factor walkthrough stand on their own.

## Related Conf42 talks

- Cedric Clyburn and Valentina Rodriguez Sosa on [the principles of platform engineering and developer experience](https://www.conf42.com/Platform_Engineering_2024_Cedric_Clyburn_Valentina_Rodriguez_Sosa_platform_empower_experience), also at Conf42 Platform Engineering 2024.
- Matty Stratton on [the journey from DevOps to cloud engineering](https://www.conf42.com/DevSecOps_2021_Matty_Stratton_From_DevOps_to_Cloud_Engineering) at Conf42 DevSecOps 2021.
- Serg Hospodarets on [platform engineering: why and how to start](https://www.conf42.com/DevOps_2023_Serg_Hospodarets_platform_engineering) at Conf42 DevOps 2023.

[Watch Justin Reock's talk](https://www.conf42.com/Platform_Engineering_2024_Justin_Reock_devops_12factor_engineering)

[Watch the talk on YouTube](https://youtu.be/4Vh76B4t6SE).

## Watch the talk

[DevOps, 12-Factor, and Platform Engineering](https://www.conf42.com/Platform_Engineering_2024_Justin_Reock_devops_12factor_engineering) at Conf42 Platform Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

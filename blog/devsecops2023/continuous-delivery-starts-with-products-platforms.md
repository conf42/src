# Continuous delivery starts with products and ends with a platform

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/devsecops2023/continuous-delivery-starts-with-products-platforms

In short: Romano Roth (Zuhlke) at Conf42 DevSecOps 2023 on architecting for continuous delivery: product mindset, built-in quality and security, platform teams

Romano Roth, Chief of DevOps and Partner at Zuhlke, used his Conf42 DevSecOps 2023 talk to argue that you can't architect for continuous delivery while still running projects. You need products, quality and security built in from the planning step, and eventually a platform team so product teams don't drown in their own toolchain.

Roth has spent 21 years at Zuhlke and is president of DevOpsDays Zürich. The talk is a broad map rather than a close-up: it walks the whole DevOps loop and picks four places where architecture decisions decide whether you can ship continuously.

## Why do projects break the value stream?

He opens with the familiar picture: business writes ideas into documents and Jira tickets, throws them over the wall to development, which throws code to testing, which throws something green to operations, which somehow gets it running, and the client looks at the result and says it isn't what they wanted. Each handover is a wall in the value stream.

His diagnosis is the project itself. A project has a start, an end, a fixed feature list and a budget, so it optimises output: features, stories, code. A product optimises outcome: did the customer's problem go away? Agile shrank the batches, he says, but teams kept doing projects. DevOps is the way to organise around a product's value stream instead.

## What does the science say to build?

Roth leans on Accelerate by Nicole Forsgren, Jez Humble and Gene Kim and its 24 capabilities in five groups: continuous delivery, architecture, product and process, lean management and monitoring, and culture. A few he singles out: trunk-based development, loosely coupled modules with clear inputs and outputs owned by teams of at most five people, and no change approval boards. He cites the State of DevOps Report 2021 gap between the highest and lowest performers: 973x more frequent deploys, 6570x faster lead time and time to restore, 3x lower change failure rate.

The Tesla full self-driving rollout serves as his worked example: a canary to drivers with high safety scores, a wider release, a rollback of a regulated car's software, then a fix forward within a day. That only works if deployment and release are separate things. "Deployment is bringing the code into production with the feature toggle off and releasing means we are going to switch on the feature toggle," Roth said at Conf42 DevSecOps 2023.

## Quality and security are architecture, not phases

On built-in quality he quotes former Tesla agile coach Joe Justice: half of what a Musk company invests in a new product goes into automated testing. Roth's route there is behaviour-driven development for acceptance criteria in given-when-then form, test-driven development below that, and a test pyramid flipped from many manual end-to-end tests to many unit tests. The goal shifts from finding bugs to preventing them.

Built-in security follows the same shift left: threat modelling during planning, merge requests, then software composition analysis, license compliance, SAST, container scanning and secret detection in the build, DAST after deploy, and scheduled pipelines that rescan what is already in production, because new vulnerabilities keep arriving for old versions. He made a 25-video series comparing such pipelines on GitHub and GitLab.

Operability gets the same treatment. You build it, you run it means architecting for observability up front, application telemetry written by developers, infrastructure as code, rehearsed disaster recovery and incident post-mortems owned by the team, not by operations alone.

## Why does it end with platform engineering?

Add all of that up and every team is running its own cloud, Kubernetes, CI/CD, monitoring, security scanners, Jira and Confluence, cost management, and somewhere in there an application. Roth calls out the result: reinvented wheels, no synergies, people who can't move between teams and very high cognitive load.

His answer is a platform team that builds a product for the product teams: runtime, DevSecOps checks, identity, centralised security and the observability stack. The rule that keeps it from becoming another silo: product teams still build their own pipelines and run their own products. The platform enables; it doesn't operate.

## Who should watch

Engineering managers and architects starting a DevOps transformation, and anyone who needs one talk that connects projects-vs-products, Accelerate and platform engineering into a single argument. If you already run a platform team, the first half will be review.

Related Conf42 talks:

- Jhonnatan Gil Chaves on [security in development and continuous delivery](https://www.conf42.com/DevSecOps_2023_Jhonnatan_Gil_Chaves_security_development_continuous_delivery) at the same event.
- Serg Hospodarets on [platform engineering](https://www.conf42.com/DevOps_2023_Serg_Hospodarets_platform_engineering) at Conf42 DevOps 2023.
- Nathen Harvey and Amanda Lewis on [building high-performing teams](https://www.conf42.com/DevOps_2023_Nathen_Harvey_Amanda_Lewis_building_highperforming_teams).

[Watch Romano Roth's talk](https://www.conf42.com/DevSecOps_2023_Romano_Roth_architect_continuous_delivery)

[Watch the talk on YouTube](https://youtu.be/WW2srirtw3M).

## Watch the talk

[How to architect for continuous delivery?](https://www.conf42.com/DevSecOps_2023_Romano_Roth_architect_continuous_delivery) at Conf42 DevSecOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

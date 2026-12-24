# Your internal developer platform needs a product manager

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/devops2023/platform-needs-a-product-manager

In short: Gal Bashan (Cisco) at Conf42 DevOps 2023 on why platform engineering becomes another silo unless the IDP is run as a product, with a PM

DevOps was supposed to break down the silo between dev and ops, and mostly renamed it. SRE did the same. At Conf42 DevOps 2023, Gal Bashan, Head of Engineering at Cisco, asks how platform engineering avoids becoming the third rebrand of the same wall, and his answer is that the internal developer platform (IDP) has to be treated as a product, with a product manager in charge of it.

## Why does every new practice end up as two groups again?

Bashan's history runs from the dev and ops silos of the 1990s and 2000s, through DevOps around 2008, to SRE around 2018. He cites a Humanitec benchmarking study putting the share of organisations that reached the DevOps ideal (every developer builds and runs what they ship) at around 3%. The rest fell into one of two patterns: a new DevOps team wedged between dev and ops as a third silo, or ops abolished on paper, with a few senior developers running a shadow ops operation nobody else understands.

SRE went the same way, because being Google isn't easy. Platform engineering pitches golden paths and paved roads built by a platform team. His question, posed for the whole session, is how we avoid seeing the same two-box diagram in two years' time with "platform engineering" written in one of the boxes.

## How do you know the platform is working?

He measures an IDP on three things: does it make building more secure, more cost-effective, and does it improve developer experience. The first two are easy to see. Developer experience is harder; cycle time, MTTR and PR or release frequency all help, but his favourite signal is attrition. Plenty of things drive it, he admits, but a team with a good developer experience doesn't see high attrition.

## Should the platform team solve problems nobody has?

The first story is from Epsagon (since acquired by Cisco), an observability company built heavily on AWS Lambda and Kinesis. A senior developer with spare time built a tool to stream sampled traces from Kinesis to local machines for debugging. A month or two later, nobody used it. Debugging on Lambda was fine, and pulling traces locally took about ten lines of code anyway.

"Just because we can solve something doesn't mean that we should solve something," Gal Bashan said at Conf42 DevOps 2023. The list of possible developer pain is long: infrastructure toil, Helm charts, boilerplate for new services, key management, missing alerts on RED metrics, code ownership, cognitive load, hard-to-write tests. Developers know which of these hurt, so ask them: interviews, retros, recent bugs and their root causes. Start from the problems, not from the solutions.

Even with the right problem, he warns against three traps: building every request one user makes, spending six months forcing a shiny technology onto the problem, and building the solution that would suit you rather than the developer you interviewed.

## Does agile still apply to internal tools?

His second story comes from his army unit, with the domain changed to bagels for security reasons. Many vendors, many proprietary bagel formats, so the team spent about six months building a generic bagel library to serve every project. The developer who wrote it came from one project, and it fitted that project perfectly. The other projects tried it for two weeks, found it too complex and too generic, and abandoned it.

The lesson is plain: an internal platform is no excuse to disappear into the lab for six months. Pick the most important pain point and the simplest solution, ship an MVP to your internal customers, get feedback, and only then move on to the next step.

## Who does that job?

Problem validation, solution validation, iterative delivery and go-to-market add up to a job description he recognises: product manager. Then he takes on the four objections you'll hear from a head of product:

- **It's another headcount.** Ask what's more expensive, one PM or a whole platform team building something nobody uses.
- **Engineering managers can do it.** Interviewing users well is a real skill, and EMs already carry people development and execution.
- **Developers know what developers want.** Then why does Elasticsearch, a product for developers, employ product managers?
- **The platform is mandatory anyway.** Then the developers will have a bad time, and so will the platform team.

That PM should be measured against the same three criteria: security, cost and developer experience.

## Who should watch

Platform team leads and engineering managers about to staff an IDP effort, and anyone who needs arguments for a platform PM. It's a talk about practice and organisation, with no tools or architecture shown.

## Related Conf42 talks

- Serg Hospodarets on [platform engineering](https://www.conf42.com/DevOps_2023_Serg_Hospodarets_platform_engineering), also at Conf42 DevOps 2023.
- George Hantzaras and Dan Mckean on [self-service DBaaS in an internal developer platform](https://www.conf42.com/Cloud_Native_2023_George_Hantzaras_Dan_Mckean_self_service_dbaas_internal_developer_platform).
- Christian Denich and Robert Hoffmann on [developer productivity platforms](https://www.conf42.com/Cloud_Native_2024_Christian_Denich_Robert_Hoffmann_developer_productivity_platforms).

[Watch Gal Bashan's talk](https://www.conf42.com/DevOps_2023_Gal_Bashan_platform_engineering_product)

[Watch the talk on YouTube](https://youtu.be/EWRQS_hrwb8).

## Watch the talk

[Platform Engineering is all about product](https://www.conf42.com/DevOps_2023_Gal_Bashan_platform_engineering_product) at Conf42 DevOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

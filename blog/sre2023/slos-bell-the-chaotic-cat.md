# Your deploys-per-day target has no finish line until an SLO draws one

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/sre2023/slos-bell-the-chaotic-cat

In short: Mandeep Ubhi (DevSRE.org) at Conf42 Site Reliability Engineering 2023 on taming unintentional chaos in product development with SLOs, toil work and focused monitoring

Ten deploys a day becomes fifteen, then twenty, because nobody ever wrote down what good enough looks like. At Conf42 Site Reliability Engineering 2023, Mandeep Ubhi, Founder and CTO of DevSRE.org, called this kind of everyday disorder the "chaotic cat": unintentional chaos that walks into a team as quietly as Tom stalking Jerry. His argument is that SRE practices, moved left into the product lifecycle, are how you bell it.

The talk is short and concept-led. Chaos engineering, which Ubhi has written a book about, injects failures on purpose; this talk is about the failures nobody planned.

## Which cats are we talking about?

Ubhi picks three themes.

**Speed.** Without a defined target for deployment frequency, teams chase an undefined one, and every number is never quite good enough. His slides ask the pointed question: do customers even care whether you are in the Elite category?

**Dependencies.** On other internal teams, on vendor products and vendor APIs. A feature can be finished and still stuck because an approval or an upgraded vendor API hasn't arrived, and incident time goes into finding the right team rather than fixing anything.

**Measuring everything.** Modern tooling lets you measure almost anything, so teams do. "In my experience, measuring everything is as bad as measuring nothing," Mandeep Ubhi said at Conf42 Site Reliability Engineering 2023. Nobody can say which dashboard panels actually help.

## Why does product versus service matter?

His root cause is a missing distinction. We talk about site or service reliability, rarely product reliability. A service is a running instance of a product; cloud providers build products, and customers consume them as services. Reliability, availability and performance matter once the product runs, so the question is how to build them in during development rather than treat SRE as an operations afterthought.

The bridge is the SLO, which he calls a balancing lever and a common language between the product paradigm (innovation, speed) and the service paradigm (stability). His example is a team adding multi-factor authentication to a login module. The user expectation is that login completes; the SLI is the ratio of successful login requests; the SLO is that 99% of logins, averaged over the previous 30 days, succeed. The product team can be as innovative as it likes as long as the new feature keeps that number, and the error budget is the margin.

## What counts as toil, and what doesn't?

Chasing dependencies and waiting on other teams falls into the SRE bucket called toil: manual, repetitive, automatable, tactical, without enduring value, and growing linearly with the service. His slides separate it from overhead, which needs conscious attention, can't be automated and has strategic value. Examples of toil: setting up environments to reproduce a production issue, upgrading libraries to meet a mandate such as TLS 1.3 by Q2, and work about work, such as one-pagers on login latency.

He is realistic about it. Toil can't be eliminated, only reduced, and it shrinks through engineering (the whole lifecycle), not just automation scripts. His tips include setting toil-reduction goals once a quarter with monthly checkpoints, keeping a few hours aside for Friday hackathons, inviting experts from other teams to run dojos (and sponsoring lunch), borrowing extra people for a breather, and, the honest one, lowering the SLO.

## How do the three themes resolve?

- **Speed**: the number of deployments is whatever the SLO allows. As long as deploys don't break the SLO, keep deploying; now there is a finish line.
- **Dependencies**: go with data. His example is a gaming app that integrates Discord. Rather than waiting on the vendor, probe the downstream dependency (or use its public status data), build trending data, and set your own SLOs with it in mind. He notes the approach has trade-offs.
- **Measuring everything**: tune monitoring to SLOs, add dependency monitoring (often missing next to application and infrastructure monitoring), and define SLOs for new features up front so they are baked into the code. The result is a higher signal-to-noise ratio and, over time, better MTTR and MTBF.

## Who should watch

Team leads and engineering managers who feel their team is busy but not moving, and developers who think SRE is somebody else's job in production. It stays at the level of concepts and examples, so pair it with a hands-on SLO implementation talk.

## Related Conf42 talks

- Mandi Walls on [automation and toil](https://www.conf42.com/Site_Reliability_Engineering_2021_Mandi_Walls_automation_toil) at Conf42 SRE 2021.
- Andrew Robinson on [health checks and dependency management](https://www.conf42.com/Cloud_Native_2021_Andrew_Robinson_improving_reliability_health_check_dependency_management) at Conf42 Cloud Native 2021.
- Prathamesh Sonpatki on [policies and contracts in distributed systems](https://www.conf42.com/Site_Reliability_Engineering_2023_Prathamesh_Sonpatki_policies_contracts_distributed_systems) at Conf42 SRE 2023.

[Watch Mandeep Ubhi's talk](https://www.conf42.com/Site_Reliability_Engineering_2023_Mandeep_Ubhi_bell_chaotic_cat)

[Watch the talk on YouTube](https://youtu.be/0mz86s5I4mo).

## Watch the talk

[Bell the “Chaotic Cat” with SRE](https://www.conf42.com/Site_Reliability_Engineering_2023_Mandeep_Ubhi_bell_chaotic_cat) at Conf42 Site Reliability Engineering 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

# Platform adoption needs tool champions, not unicorns

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/platform2023/platform-adoption-needs-champions-not-unicorns

In short: Caio Medeiros Pinto (Citigroup) at Conf42 Platform Engineering 2023 on three practices that keep a platform team adopted, staffed and trusted

Building the platform is the easy half. Getting the rest of the company to use it, and keeping the platform team from burning out while they do, is where most efforts stall. At Conf42 Platform Engineering 2023, Caio Medeiros Pinto, DevOps & EE Lead at Citigroup, boils his fix down to three practices: customer-centric leadership, using your own platform, and forming a champion per tool.

He speaks from the trenches: enablement work at Red Hat's Open Innovation Labs, then running a platform-as-a-service team that gave development teams CI/CD and code versioning as a service. This is a people-and-process talk, short on YAML and long on the ways adoption goes sideways.

## Who is platform engineering actually for?

Caio starts from the platformengineering.org definition (designing and building toolchains and workflows that enable self-service for engineering organisations) and lists three reasons companies want it: standardisation and control, lower cognitive load for product teams, and more reliable, stable platforms.

He is blunt about scope. Platform engineering, he says, is "something for medium and big companies, it's not for small companies". A company with three to five teams won't fund a team that only serves internal customers. The trouble starts when you have dozens of teams, each with its own habits.

## The three roadblocks

He groups the failure modes into three:

- **Lack of time and high demand.** Product teams have no time to become experts in secret management or deployment tooling, so tech debt piles up. And when the platform works, demand grows: more teams, more questions, more requests, until the shiny strategic platform becomes the single point of failure.
- **Ways of working and thinking.** Detractors who prefer the old way, compliance flows that slow everything down, oddly specific requirements, clashing priorities, and language barriers between teams in different countries.
- **People.** Rotation, motivation, cognitive limits, and what he calls market temptation: your best platform engineers get poached.

## Practice one: lead like the customer is down the hall

The platform team's customer is the product team, and the leader's job is to keep the team close to that customer and steer by objectives that make priorities obvious. The platform should fit this company's policies and ways of working, not a vendor's idea of the average company. Onboarding should be smooth enough that a team plugs its application in and gets back to its core business. This is the answer to the time-and-demand problem: someone has to decide what the platform team does next, and that decision should come from what customers actually need.

## Practice two: eat your own platform

Define metrics for how teams use the platform, then apply the same metrics to the platform team. A platform team that tells everyone to use the platform but doesn't use it to build the platform is selling something it has never tried. Caio adds showcases and demo days so the team can show its wins from its own experience.

## Practice three: one champion per tool

A platform is a toolbox (his slide example: Kibana, Kubernetes, Grafana), and nobody can be deep in every tool. Everyone on the team is T-shaped with a shared general knowledge, and each tool gets a champion who owns its training, documentation structure and configuration. The leader delegates and trusts. The catch is that champions must share what they know. Caio said at Conf42 Platform Engineering 2023: "We don't want to generate people that cannot be replaced or people that cannot have a background backup, right?" A champion who hoards knowledge is just a bus factor of one with a better title.

## Who should watch

Engineering managers starting a platform team, and platform leads whose adoption numbers are stuck. If you want architecture diagrams, this isn't that talk. Caio also points to further material: Manuel Pais on platform as a product, Mallory Haigh on DevOps and platform engineering, the Puppet State of DevOps Report 2023, and Nicki Watt on people, process and platform.

## Related Conf42 talks

- Romano Roth on [the digital factory](https://www.conf42.com/Platform_Engineering_2023_Romano_Roth_the_digital_factory), where the platform team is the foundation, at the same event.
- Cansu Kavili Ornek and Val Yonchev on [team topologies principles for platform engineering](https://www.conf42.com/Platform_Engineering_2024_Cansu_Kavili_Ornek_Val_Yonchev_topologies_principles_engineering) at Conf42 Platform Engineering 2024.
- Robert Kelly on why [platforms must be small, regardless of their size](https://www.conf42.com/Platform_Engineering_2024_Robert_Kelly_size_small_platforms), at Conf42 Platform Engineering 2024.

[Watch Caio Medeiros Pinto's talk](https://www.conf42.com/Platform_Engineering_2023_Caio_Medeiros_Pinto_3_practices_to_ensure_a_smooth_platform_engineering_ad)

[Watch the talk on YouTube](https://youtu.be/9AsrE_iAO7U).

## Watch the talk

[3 Practices to ensure a smooth Platform Engineering adoption](https://www.conf42.com/Platform_Engineering_2023_Caio_Medeiros_Pinto_3_practices_to_ensure_a_smooth_platform_engineering_ad) at Conf42 Platform Engineering 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

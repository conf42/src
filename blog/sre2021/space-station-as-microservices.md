# The ISS is microservices in orbit, technical debt included

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/sre2021/space-station-as-microservices

In short: Robert Barron (IBM) at Conf42 Site Reliability Engineering 2021 on what the International Space Station's modular design teaches SREs about reliability

The International Space Station's main oxygen generator is old enough that it is hard to find anyone on Earth who still knows it well. At Conf42 Site Reliability Engineering 2021, Robert Barron, an AIOps and SRE solution architect at IBM who helps clients adopt SRE, tells the history of space stations as an architecture story: monoliths, sidecars, modular microservices, and the technical debt that orbits with them.

It is a history talk with lessons attached rather than a technical walkthrough, and a fun one: space exploration is his hobby, and it shows.

## Spacecraft are stateless, space stations are not

His first distinction: a mission like a Moon landing is a deployment pipeline. You launch, reach the target, do the work and come home, and if it fails you retry from the start. Apollo 13 was not repaired; Apollo 14 flew its mission instead. A space station is a stateful application with data, crews and a huge investment, so when something breaks you recover in place.

## Monolith, sidecars, microservices

Space stations went through three generations. The 1970s stations were monoliths, launched in one piece and often impossible to resupply. Salyut 6 and 7 were transitional, a core station with sidecar modules added for engineering and science. Mir, the ISS and China's Tiangong are modular, built in stages.

Skylab is his monolith example: the top third of a Saturn V turned into a station, so roomy that astronauts tested a jetpack and ran laps inside, and launched with all its equipment and supplies at once. The ISS is bigger overall but each module is far smaller. It took nearly 50 shuttle and rocket flights between 1998 and 2011, with solar panels moved as power needs grew, life support and engineering first, then science and commercial payloads, and standard payload racks that let experiments be swapped like containers. One planned module never flew: a dedicated habitation module turned out to be unnecessary, so astronauts sleep wherever they find space.

## Three oxygen systems and a lesson in debt

Oxygen is the resiliency case study. The original system, Elektron, inherited from Mir, makes oxygen from water but leaves a byproduct that clogs the system, technical debt since 1998. A 2006 Oxygen Generation System used the same idea with less maintenance. A 2018 system from ESA changes the approach entirely, turning carbon dioxide into oxygen and producing water for the other two. Behind all three sit chemical oxygen generators and bottled oxygen. In more than 20 years, there has never been a serious oxygen problem for the crew.

But Elektron is still meant to supply over half the oxygen, its experts are disappearing, and the less modular Russian segment makes parts hard to replace.

> "Technical debt is the biggest problem that we have in the industry. It's crippling."

Robert Barron said that at Conf42 Site Reliability Engineering 2021. His fix is ESA's: do not solve the same problem better every time, change the design so the problem never appears.

## Spacesuits, CIMON and a drilled hole

Three smaller stories carry the rest. A spacewalk was postponed in 2019 because the two astronauts scheduled for it, both women, could not each assemble a suit in the right size from the spare parts on board, most of which had been sized for men. That is resource management: you never know when you will need a new node for your Kubernetes cluster, or a smaller spacesuit.

CIMON, a free-flying assistant that shows astronauts manuals and troubleshooting steps, does most of its AI work on Watson in the IBM Cloud, hundreds of kilometres below. His point is lowering the cost of learning: we cannot staff every on-call rotation with astronauts.

And in 2018, an air leak was traced to a hole that had been drilled, not punched by a micrometeorite, in a recently docked spacecraft. No public explanation has ever been published. Blameless postmortems are the goal, he says, but sometimes politics sits above the incident and you cannot stay as detached as you would like.

## Politics shipped the station

The station was proposed in 1969, announced in 1984 and cancelled in 1993, decades of design without construction. What finally got it built was international cooperation, chiefly between the United States and Russia. The business of the ISS is being international. For SREs, that means aligning reliability goals with what the business is actually for.

> "Don't decide your technology before you decide what you want to do with it."

## Who should watch

SREs who like their lessons with a story, and anyone who has to explain technical debt to people who sign budgets. The oxygen systems are a ready-made slide for that meeting.

Related Conf42 talks: [Giulio Vian on technical debt as a metaphor](https://www.conf42.com/DevSecOps_2022_Giulio_Vian_technical_debt_right_metaphor_continuous_update), and from the same conference [Dmitry Vinnik on broken windows in legacy systems](https://www.conf42.com/Site_Reliability_Engineering_2021_Dmitry_Vinnik_broken_windows_legacy_systems__poor_quality_gaps) and [Quintessence Anx on effective incident response](https://www.conf42.com/Site_Reliability_Engineering_2021_Quintessence_Anx_dont_panic_effective_incident_response).

[Watch Robert Barron's talk](https://www.conf42.com/Site_Reliability_Engineering_2021_Robert_Barron_MicroservicesCloud_International_Space_Station_for_R)

[Watch the talk on YouTube](https://youtu.be/NVXUhQMucAo).

## Watch the talk

[Microservices above the Cloud - Designing the International Space Station for Reliability](https://www.conf42.com/Site_Reliability_Engineering_2021_Robert_Barron_MicroservicesCloud_International_Space_Station_for_R) at Conf42 Site Reliability Engineering 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

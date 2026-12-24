# Build the thinnest viable platform, and measure it by the team

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/platform2024/team-topologies-principles-platform-engineering

In short: Cansu Kavili Ornek (Red Hat) and Val Yonchev (Team Topologies) at Conf42 Platform Engineering 2024 on Team Topologies principles for platforms

A Kubernetes cluster is not a platform, and a department with platform in its name is not a platform team. Cansu Kavili Ornek, Associate Principal Specialist Solution Architect at Red Hat, and Val Yonchev, Head of Customer Success at Team Topologies, spent their Conf42 Platform Engineering 2024 talk on eight principles from Team Topologies that separate platforms people use from platforms people route around. The short version: a platform exists to speed up flow, cut cognitive load and give teams autonomy, and if it doesn't, decommission it.

The two have built platforms together for about seven years across very different domains, and the talk is full of field stories rather than theory. It assumes you have at least skimmed the book.

## What is a platform for?

Three jobs, all at once: accelerate the flow of value, reduce cognitive load across the whole socio-technical system, and enable substantial autonomy for the teams consuming it. A platform team, in Team Topologies terms, is a grouping of teams (stream-aligned, complicated-subsystem and others) producing a compelling internal product, not one team and not an org chart box.

## The team is the unit, so say development experience

Val's first principle is about language. Leaders talk about developer productivity and developer experience, and the words push them to measure individuals. The team is the smallest unit of delivery, so measure productivity, experience and platform value per team: development productivity, development experience.

## Should this platform exist at all?

Cansu tells of an organisation whose new platform team, with good intentions, collected common services and became the bottleneck, raising cognitive load instead of cutting it. Money already spent is no argument for continuing; re-evaluate or even start over.

The Team Topologies answer is the thinnest viable platform. Product owners build magnificent castles when developers need a skateboard or a tent, and the minimum can be as small as a wiki page. To decide what goes in, they use event storming from domain-driven design to draw boundaries between platform teams, and Wardley mapping to decide build versus buy. Val's verdict on one client that wrote its own service mesh: "For Christ's sake, why?"

## Treat the platform as a product, for several kinds of customer

A government agency engagement gave them three developer personas: default path users who want the golden path and nothing else, adaptive users who want to tweak parts (say, testing) through configurable services, and innovative users who experiment and should be able to contribute back. One size fits none.

Build for one representative team first. In a Finnish insurance engagement in 2018, a stream-aligned team, an enabling team and platform team members worked in one room; the platform team built only what that application needed to reach production, and new ideas went to the team at the next table for a yes or no. They also argue for making platform services optional where security allows, because internal competition improves products the way Android and iPhone push each other.

## Platforms have layers, and teams need APIs

Platform engineers are developers too, so the infrastructure under the platform should be just as easy to consume. Between teams, a team API (published as a template on the Team Topologies GitHub) says what a team offers and plans, so consumers don't need a meeting. And since no platform is ever intuitive enough, time-boxed enabling teams help consumers adopt it and feed what they learn back.

"Team topology is a verb," Val Yonchev said at Conf42 Platform Engineering 2024. Like sourdough, it is continuous practice, never a big bang, and not always great results.

Their closing definition: platform engineering is a culture of building platform services that are easy to consume, reduce cognitive load, keep evolving, and are economically viable.

## Who should watch

Platform leads who were handed a mandate and a headcount, and managers deciding how to measure a platform team. Pair it with the book.

## Related Conf42 talks

- Cedric Clyburn and Valentina Rodriguez Sosa on [platform as a product with Backstage](https://www.conf42.com/Platform_Engineering_2024_Cedric_Clyburn_Valentina_Rodriguez_Sosa_platform_empower_experience), from the same event.
- Robert Kelly on why [platforms must be small, regardless of their size](https://www.conf42.com/Platform_Engineering_2024_Robert_Kelly_size_small_platforms).
- Caio Medeiros Pinto on [three practices for a smooth platform engineering adoption](https://www.conf42.com/Platform_Engineering_2023_Caio_Medeiros_Pinto_3_practices_to_ensure_a_smooth_platform_engineering_ad).

[Watch Cansu Kavili Ornek and Val Yonchev's talk](https://www.conf42.com/Platform_Engineering_2024_Cansu_Kavili_Ornek_Val_Yonchev_topologies_principles_engineering)

[Watch the talk on YouTube](https://youtu.be/g1QRPtTDgDQ).

## Watch the talk

[Principles of Team Topologies Applied to Platform Engineering](https://www.conf42.com/Platform_Engineering_2024_Cansu_Kavili_Ornek_Val_Yonchev_topologies_principles_engineering) at Conf42 Platform Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

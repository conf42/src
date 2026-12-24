# Your platform became a monolith, so break it up like one

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/platform2024/platforms-must-feel-small

In short: Robert Kelly (Liatrio) at Conf42 Platform Engineering 2024 on why enterprise platforms must feel small, whatever their size, built as a platform of platforms

The enterprise platform was supposed to be the easy button, and in many companies it has turned into the thing developers route around. At Conf42 Platform Engineering 2024, Robert Kelly, VP of Technology Enablement at Liatrio, argues in a tight 15 minutes that platforms grew into monoliths by Conway's Law, and that the fix is the one we already use for monolithic applications: split it into a platform of platforms that, to its users, still feels small.

## What is a platform supposed to be?

He doesn't redefine the word, he borrows two definitions. The CNCF platforms white paper: an integrated collection of capabilities defined and presented according to the needs of the platform's users. Martin Fowler's: a foundation of self-service APIs, tools, services, knowledge and support arranged as a compelling internal product. Both boil down to abstraction, hiding the complexity underneath behind a simpler interface.

Then the uncomfortable test: if you called your platform's customers and asked whether it is easy, what would they say? If the platform, or the team behind it, makes something harder than it would otherwise be, it isn't helping.

## Platforms are disruptive, in the wrong way

Kelly leans on Clayton Christensen's The Innovator's Dilemma: products based on disruptive technologies are typically cheaper, simpler, smaller and more convenient to use. Internal platforms aren't trying to disrupt AWS or Azure. They are meant to disrupt enterprise processes: the toil, the ticket queues, the painful approvals between a team and production. That's where most of a platform's value lives.

Few platform teams would describe their platform as cheaper, simpler and smaller, and his explanation is history. The platform was usually built by a DevOps team, shaped by the organisation around it, and grew to keep up. It now spans hundreds of tools across dozens of automation paths, and "platforms have become synonymous with the term tool sprawl," Robert Kelly said at Conf42 Platform Engineering 2024. Platform engineers spend their days integrating the latest tools instead of solving business problems with the teams they serve. The snowball has become a monolith, like other enterprise applications before it.

## A platform of platforms

Look at the platform from above and it is really a sum of capabilities: the internal developer portal, CI/CD, security tooling, observability, cloud infrastructure, FinOps, governance, and fast-growing AI/ML. Some are bought, some are built, each is complex in its own way, and together they are too much for one team to support well.

So stop treating them as one thing. Each capability may be its own platform with its own team and product roadmap. The rule that keeps this from fragmenting the developer experience: how users interact with all of them shouldn't be distinctly different, and the platform just shouldn't feel large. (He also counts, with some self-awareness, how many times he has said the word platform.)

## Where do you start? The thinnest viable platform

Like breaking up any monolith, start small. Kelly points to the thinnest viable platform from Team Topologies by Matthew Skelton and Manuel Pais: the smallest set of APIs, documentation and tools that accelerates the teams using it. Sometimes version 1.0 of a platform is a wiki page.

The Team Topologies interaction model matters more than the size. If the platform team provides capabilities as a service, behind self-service portals and APIs, then new features don't force consuming teams to change how they work. Adoption costs little, and the platform feels small no matter how much automation sits behind it.

## What changes for the platform team?

Breaking up the monolith needs a strategy, and he lists the tools: value stream mapping and domain-driven design to find the boundaries and how many platforms you really have; investing in the platform as a product even if nobody did before; raising the bar on standards and treating everything as code; leaning on APIs and self-service; real user feedback and usage metrics; and inner sourcing with pull requests so the internal community can contribute alongside the platform teams.

He closes with his own punchline: a big change, a lot of lift, and a lot to take on at once. Easy, right?

## Who should watch

Heads of platform or DevOps in large organisations where one team owns hundreds of tools, and anyone making the case to split a platform team. It's short and opinionated, a conversation starter rather than a playbook.

## Related Conf42 talks

- Marina Burkhardt and Martin Sakowski, at the same event, on [the future of platform engineering](https://www.conf42.com/Platform_Engineering_2024_Marina_Burkhardt_Martin_Sakowski_future_platform_engineering).
- Cansu Kavili Ornek and Val Yonchev on [team topologies and platform principles](https://www.conf42.com/Platform_Engineering_2024_Cansu_Kavili_Ornek_Val_Yonchev_topologies_principles_engineering).
- Spiros Economakis on [building a self-serve platform with ChatOps](https://www.conf42.com/Platform_Engineering_2023_Spiros_Economakis_building_a_platform_with_selfserve_powers_using_chatops_).

[Watch Robert Kelly's talk](https://www.conf42.com/Platform_Engineering_2024_Robert_Kelly_size_small_platforms)

[Watch the talk on YouTube](https://youtu.be/un_FOIzFkqE).

## Watch the talk

[Platforms MUST Be Small, Regardless of Their Size](https://www.conf42.com/Platform_Engineering_2024_Robert_Kelly_size_small_platforms) at Conf42 Platform Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

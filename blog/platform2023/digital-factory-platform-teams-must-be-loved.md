# A platform nobody is forced to use is the base of the digital factory

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/platform2023/digital-factory-platform-teams-must-be-loved

In short: Romano Roth (Zuhlke Group) at Conf42 Platform Engineering 2023 on the digital factory, with an opt-in platform team as its foundation

If your platform team needs a mandate to get users, you have built another silo with a nicer logo. That is the core of Romano Roth's talk at Conf42 Platform Engineering 2023. Romano, Chief of DevOps and Partner at Zuhlke Group, describes a digital factory, the end-to-end machine from board-level idea to shipped product and back again, and puts an opt-in platform team at its foundation.

Romano has been at Zuhlke for 21 years. He runs the monthly DevOps Meetup Zurich, presides over DevOpsDays Zurich and has a YouTube channel with more than 100 videos on DevOps, platform engineering, architecture and leadership. He knows the walls he is about to describe.

## What breaks the value stream?

He opens with the picture most consultants see on day one. The business writes plans into Word documents and Jira tickets and throws them over the wall of confusion to development. Development builds something and throws it to testing, which tests something and throws it to operations, which says it will never work in production and then makes it work anyway. The customer looks at the result and says that is not what they wanted. Every handover is a wall, and the walls come from the silo org chart.

DevOps, in his definition, is a mindset, a culture and a set of technical practices to continuously deliver value. He skips the DevSecOps vs BizDevOps naming war: any team needed for the product belongs in it, so just call it DevOps. He cites the State of DevOps research and the book Accelerate for the payoff, including the 973 times higher deployment frequency for high performers.

## Why doesn't DevOps scale on its own?

His two failed scaling patterns are familiar. A central DevOps team between dev and ops is a fine starting point but just another silo. Fully cross-functional product teams fix the walls but bring inconsistency, redundancy and a heavy cognitive load: every team ends up integrating and maintaining its own continuous delivery pipeline (continuous exploration, CI, CD and release on demand), even on all-in-one platforms that still need third-party tools bolted in.

Then come the symptoms he sees at clients. Onboarding takes weeks or months before a new engineer has access to the repo, pipeline and Kubernetes cluster. A new cluster, VM or database takes ages to provision and then has to be configured by hand from a Word document or Jira ticket. Switch on vulnerability scanning, license compliance and software composition analysis and you get a flood of findings nobody can triage. The outcome: slow time to productivity, slow time to market, low quality and no standards.

## What is a digital factory?

Romano builds the picture top-down. The board has a vision (his example: a small drone company that wants more market share). The portfolio level holds the big initiatives and picks the most promising one, a drone that can lift heavy weights. Product managers turn it into features, features become user stories, teams build them. If the idea needs a new team, the platform engineers give it a working platform, CI/CD pipeline included. The product ships, and then feedback flows back to every level, customer feedback and telemetry alike, so the board can check whether its hypothesis was right and decide whether to keep investing.

That loop is the digital factory. The platform team builds API gateways, CI/CD pipelines, repositories, synthetic test data and Kubernetes clusters, creating value for product teams, who create value for customers. Product teams still build and run what they make.

## Why must it be opt-in?

This is the line worth remembering. Romano said at Conf42 Platform Engineering 2023: "They don't need to use it, they can use it. They need to love that product." And, a moment later: "So the platform itself is a product and you should never force the teams to use this platform."

He is also clear that a platform is not the whole factory. It needs the right architecture for scalability, quality standards and APIs, data pipelines that feed decisions, customer experience built on that data, agile program delivery across teams, and product management connecting strategy to execution.

## Who should watch

Leaders who have to explain to a board why a platform team is worth funding, and platform engineers who want the big-picture framing. It is a concept talk with no demos, and a clear one.

## Related Conf42 talks

- Romano Roth's follow-up on [AI-augmented DevOps with platform engineering](https://www.conf42.com/Platform_Engineering_2024_Romano_Roth_aiaugmented_devops_engineering) at Conf42 Platform Engineering 2024.
- Caio Medeiros Pinto on [three practices for smooth platform engineering adoption](https://www.conf42.com/Platform_Engineering_2023_Caio_Medeiros_Pinto_3_practices_to_ensure_a_smooth_platform_engineering_ad) at the same event.
- Tomasz Manugiewicz on [Trust Driven Development, a DevOps transformation in practice](https://www.conf42.com/Chaos_Engineering_2023_Tomasz_Manugiewicz_trust_driven_development_devops_transformation_practice) at Conf42 Chaos Engineering 2023.

[Watch Romano Roth's talk](https://www.conf42.com/Platform_Engineering_2023_Romano_Roth_the_digital_factory)

[Watch the talk on YouTube](https://youtu.be/czBslOClK1E).

## Watch the talk

[The Digital Factory](https://www.conf42.com/Platform_Engineering_2023_Romano_Roth_the_digital_factory) at Conf42 Platform Engineering 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

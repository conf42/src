# Centralise the expertise, hand the innovation back to app teams

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/platform2024/centralise-expertise-decentralise-innovation

In short: Marina Burkhardt and Martin Sakowski (AWS) at Conf42 Platform Engineering 2024 on decentralised platforms built from blueprints, not one central bottleneck

The usual internal platform turns its own team into the bottleneck: every app team's feature request lands in one queue. At Conf42 Platform Engineering 2024, Marina Burkhardt, Solutions Architect at AWS, and Martin Sakowski, Senior Solutions Architect at AWS, argue for redrawing what counts as the platform: a mix of central services and shared blueprints that app teams pick from, adapt and own, so the expertise stays central while the innovation moves to the teams closest to customers.

## Do standards kill creativity?

Sakowski opens with a sheet of paper. DIN A4 is exactly 210 by 297 millimetres, one sixteenth of a square metre, and because nobody argues about it, envelopes, folders, drawers and printers all fit. You do have to break your long sentence onto a new line, but nobody claims A4 has stopped anyone writing or drawing. HTTP is the same story: a fixed standard that made the web possible instead of limiting it.

"Standards actually enable innovation," Martin Sakowski said at Conf42 Platform Engineering 2024. The platform's job is to provide the abstractions and standards that remove cognitive load, so teams get speed and still meet their requirements.

## What makes a platform worth using?

Burkhardt gives three characteristics:

- **Enabling, with transparent, shared components.** "A platform shouldn't be a black box," Marina Burkhardt said at Conf42 Platform Engineering 2024. Document it, open-source the code at least internally, and share components so nobody reinvents the wheel. Transparency builds a sense of shared responsibility.
- **Extensible and scalable.** You can't predict every team's needs, so stay flexible about tools and architectural patterns, and automate (she names AWS CDK) so onboarding keeps pace as teams arrive.
- **Evolutionary.** Treat the platform as a product: it should lower total cost of ownership and get easier to use over time.

Good intentions don't scale without mechanisms, so she adds four: abstractions that hide complexity, sane defaults that minimise mistakes, automation that raises velocity, and controls that enforce compliance.

## Why does the central model break?

Sakowski quotes Peter Gillard-Moss of Thoughtworks: platforms are a way of centralising expertise while decentralising innovation to the customer or user. Innovative teams are small and self-sufficient, and they make most decisions on their own.

In the centralised model, the platform team owns and operates everything, and app teams request features. That moves cognitive load from app teams to the platform team, and with enough app teams the platform team becomes the bottleneck. You've centralised the innovation along with the expertise.

In the decentralised model, the platform team publishes blueprints, and app teams own the whole lifecycle of what they build from them. They don't drown in cognitive load because the blueprints carry the platform team's abstractions; they still meet central requirements, and they can evolve the stack themselves or with the platform team.

## Three ownership patterns, and you don't have to pick one

Burkhardt walks through the patterns she sees most with AWS customers:

1. **AWS accounts as the platform.** An account vending machine, owned by the platform team, hands out accounts with networking (VPCs, subnets, routing), observability (logs, metrics, CloudWatch dashboards) and security pre-built, using AWS Organizations, AWS Config, CloudWatch and IAM. High flexibility, lower abstraction.
2. **Managed clusters as the platform.** For teams who just want to run containers, the platform team runs multi-tenant clusters with CI/CD, ingress control, access management and health checks. Less flexibility, more abstraction.
3. **Deployable application patterns.** Ready-made blueprints such as CDK constructs that teams customise, often best suited to high-performing teams already comfortable with their own accounts.

The punchline is freedom of choice. In their four-team example, one team builds everything on a vended account, one uses a managed cluster plus a Helm-chart pattern, one uses the cluster alone, and the serverless team uses templated serverless patterns. All of it is the platform.

## Golden path, paved road, floating platform

They frame the blueprints as the golden path on a paved road: the opinionated, supported way, with room to step left or right inside the guardrails. Sometimes the detour becomes the next golden path. To run it, borrow from open source: version components, give each its own lifecycle to shrink the blast radius, make them usable with docs, scaffolding and a CLI, customisable with parameters, escape hatches and forks, transparent, and self-service through APIs.

Their last image is the best one. The base you build on, such as the AWS cloud, keeps evolving. If your platform doesn't, it becomes a sinking platform that makes things harder than going native. Keep adapting and you have a floating platform that stays ahead of the base.

## Who should watch

Platform leads whose team has become a ticket queue, and architects deciding how much of the stack app teams should own. It is a conceptual talk with AWS examples, not a product demo.

## Related Conf42 talks

- Robert Kelly, at the same event, on [why platforms must feel small](https://www.conf42.com/Platform_Engineering_2024_Robert_Kelly_size_small_platforms).
- Cansu Kavili Ornek and Val Yonchev on [team topologies and platform principles](https://www.conf42.com/Platform_Engineering_2024_Cansu_Kavili_Ornek_Val_Yonchev_topologies_principles_engineering).
- Caio Medeiros Pinto on [three practices for smooth platform engineering adoption](https://www.conf42.com/Platform_Engineering_2023_Caio_Medeiros_Pinto_3_practices_to_ensure_a_smooth_platform_engineering_ad).

[Watch Marina Burkhardt and Martin Sakowski's talk](https://www.conf42.com/Platform_Engineering_2024_Marina_Burkhardt_Martin_Sakowski_future_platform_engineering)

[Watch the talk on YouTube](https://youtu.be/CJYDT6acbPM).

## Watch the talk

[The Future of Platform Engineering](https://www.conf42.com/Platform_Engineering_2024_Marina_Burkhardt_Martin_Sakowski_future_platform_engineering) at Conf42 Platform Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

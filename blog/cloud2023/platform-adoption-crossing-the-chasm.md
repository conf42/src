# Your internal platform has a chasm to cross, and sticks come last

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/cloud2023/platform-adoption-crossing-the-chasm

In short: Omer Kahani (Snyk) at Conf42 Cloud Native 2023 on using the technology adoption lifecycle to get R&D teams onto an internal developer platform

A platform team that ships a great tool nobody migrates to has shipped nothing. At Conf42 Cloud Native 2023, Omer Kahani, Staff Software Engineer in the Platform Infra Group at Snyk, borrows the technology adoption lifecycle from product marketing and applies it to R&D: segment your teams into innovators, early adopters, majority and laggards, treat each group differently, and reach for mandates only after everything else.

His framing is platform as a product. Snyk's infra group is three teams that don't do company-wide ops or on-call; they build a paved path to lower cognitive load for everyone else. So the only way their work creates value is adoption, whether the change is a minor version bump of a Helm chart that provisions Postgres or a new Git branching strategy.

## Who goes first?

The model dates from 1957 and was popularised by Crossing the Chasm. Kahani's twist is mapping it onto teams rather than customers, and redoing the mapping before every migration, because teams change behaviour over time.

**Innovators** are excited by novelty and will tolerate bugs and missing docs. They become design partners: one or two teams to test assumptions with while you build. Pick teams whose applications carry little or no customer risk, and who can free time in their sprint to pair with you.

**Early adopters** still like new things but need a real problem solved. They are the group for a proof of concept just before GA, and the group that validates the onboarding guides the majority will rely on. Again: teams with trust in you and time to spare.

## The majority is where projects die

In the model the majority is about 68% of the population, and it cares about its day job, not your tool. Kahani sees two failure modes: a product that doesn't solve a problem (user research and design partners should catch that), and a migration that is too difficult. The value of any tool is reduced by the effort of adopting it, so a great product with a painful migration delivers almost nothing. Omer Kahani said at Conf42 Cloud Native 2023: "Good product and low migration effort should be our goal."

Two practices from Snyk lower that effort. First, self-serve migration: when the internal deployment tooling gained new options that required every application team to change its deployment configuration, the platform team opened the pull requests for them automatically, so migrating became a review and a click on merge. Second, docs tested by someone forbidden to improvise: a team member follows the guide word by word, doing nothing that isn't written down, and every place they get stuck is a doc bug.

## Laggards usually have a reason

The classic model says laggards hate change. Kahani's version is kinder and more accurate for R&D: the last team may run a production-critical application that can't afford downtime, own a legacy system nobody fully understands, or be on the hook for a major milestone with no room to touch its deployment process. What helps them is just-in-time knowledge: pair with them, bring the migration expertise, and let them bring the application context.

## Trust first, sticks last

For the majority he adds two more levers. Trust: celebrate early adopters publicly (at Snyk, the R&D sprint demo) and make it a rule that every PoC ends with as many people as possible hearing about it. Pick early adopters that represent as many use cases and groups as possible, and recruit the people others already listen to; at Snyk those were group-level staff engineers. When the infra group set out to replace the continuous delivery system, everyone in the group had been at the company under a year, so they took their blueprints to those staff engineers early, asked where they saw problems, and used the answers to prioritise and to spot early adopters. Those engineers later turned up in Slack threads pointing people at the infra group.

Then sticks: a realistic support deadline (with two-week sprints, give four to six weeks or more so teams can plan it in) and, if needed, senior management asking teams to make time. Omer Kahani said at Conf42 Cloud Native 2023: "Sticks are not excuse for not doing anything else." Done in that order, the stick lands on people who already trust the product, and frustration stays low.

## Who should watch

Platform and infra engineers with a migration on the roadmap, and engineering managers who keep being asked to mandate one. It is a short, practical talk with no tooling to install, just a framework you can apply to your next deprecation.

## Related Conf42 talks

- Caio Medeiros Pinto on [3 practices to ensure a smooth platform engineering adoption](https://www.conf42.com/DevOps_2024_Caio_Medeiros_Pinto_smooth_platform_engineering_adoption) at Conf42 DevOps 2024.
- George Hantzaras and Dan Mckean on [a self-service DBaaS for your internal developer platform](https://www.conf42.com/Cloud_Native_2023_George_Hantzaras_Dan_Mckean_self_service_dbaas_internal_developer_platform), also at Conf42 Cloud Native 2023.
- George Hantzaras and Dan Mckean on [building internal developer platforms with Kubernetes operators](https://www.conf42.com/Cloud_Native_2024_George_Hantzaras_Dan_Mckean_internal_developer_kubernetes) at Conf42 Cloud Native 2024.

[Watch Omer Kahani's talk](https://www.conf42.com/Cloud_Native_2023_Omer_Kahani_patterns_adoptions_depreciation)

[Watch the talk on YouTube](https://youtu.be/l2guSHfNaLI).

## Watch the talk

[Patterns of Adoptions and Depreciation](https://www.conf42.com/Cloud_Native_2023_Omer_Kahani_patterns_adoptions_depreciation) at Conf42 Cloud Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

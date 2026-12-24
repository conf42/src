# The million-dollar platform is a spreadsheet before it's a portal

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/platform2024/platform-engineering-million-dollar-math

In short: Krzysztof Halasa (BlueSoft) at Conf42 Platform Engineering 2024 on why a platform is an org change, and the $1.44M a year it saves

Every developer team that spends release week begging another team for a Kafka topic is burning money nobody budgeted for. At Conf42 Platform Engineering 2024, Krzysztof Halasa, IT Management Advisor at BlueSoft, puts a number on it: for a company spending about $5 million a year on IT, the lack of a platform costs roughly $1.44 million annually, and a well-built platform gets most of that back.

It is a short talk aimed at managers more than at people writing Terraform, and it says so up front: platform engineering is mostly an organisational change with some technology attached.

## Why call it an organisational change?

Halasa draws on four years of building internal developer platforms, as a manager of several and an advisor to teams doing it for the first time. His definition is refreshingly unglamorous. "If you treat your developers as you normally treat your clients," Halasa said at Conf42 Platform Engineering 2024, and design services around their needs, you have become a platform engineer.

The preconditions he lists are about authority, not tooling. Responsibilities must be clearly defined for the platform team and every other team. The platform team needs the mandate to implement those responsibilities across the DevOps toolset, so the same job is not done three times by three teams. Only then come orchestrators and SecOps tooling. His summary: platform engineers focus on developers' needs, not on DevOps tools.

The process is plain product development. Analyse the users (developers), plan the architecture, define services, choose an interface, then deploy by changing team structures, setting business metrics and agreeing SLAs. The analysis phase is where he puts the weight, and the one line worth pinning above the planning board: "You shouldn't tailor organization to fit the platform."

## What does a good platform feel like on day one?

The example is the strongest part. A new stream-aligned team posts a request through the platform's channel: a Java application, a data store, exposure to the public network, integrations with a core banking system and a regulatory system, about a thousand transactions a day, mostly from Polish locations.

Minutes later, with no platform engineer in the loop, the team has a repository containing a demo service in their language. The demo service already has CI/CD pipelines deploying into their own Kubernetes space (a namespace, a dedicated cluster, or occasionally a VM), is wired into logging, monitoring and tracing, talks to a database, exposes an API, and publishes and consumes topics. Instructions come attached. The team can ship to end users on the first day instead of spending week one collecting network requirements.

## Three layers, and the portal is optional

On the technology side Halasa describes three layers. At the bottom is the DevSecOps layer most large companies already have, though rarely organised, deduplicated or automated. Platform engineering adds an orchestration layer, the definitions of platform services plus the scripts that change each underlying tool (create the namespace, the database, the observability index, the repository, copy in the demo service). On top sits the interface layer.

He is pragmatic about that top layer: it does not have to be a Backstage instance or even a portal. Simple APIs or Jira tickets work, though dedicated tools pay off as the platform matures. He also expects AI and chatbots to show up in the interface layer soon.

## Where the $1.44 million comes from

The closing calculation is simple enough to redo with your own numbers, which is the point:

- 10 application teams, about six developers each
- an average rate of $50 an hour
- one release per team per month, 12 a year
- one week of team effort per release on non-feature work: environments, observability hookups, security, network integration, and chasing the people who create databases and topics

That is 10 × 6 × $50 × 40 hours × 12 releases, or $1,440,000 a year. Halasa puts it at 15 to 20 percent of the IT budget in such a company, and argues the saving scales with size. Long-lived applications need less than a week per release and new teams need far more; the week is his blended figure.

## Who should watch

Engineering managers and heads of platform who need to justify a platform team to someone holding a budget. If you already run a mature IDP, the content is familiar, but the cost model is a handy template for the next budget meeting. Halasa also mentions his online course on platform engineering for managers, so expect a brief plug.

## Related Conf42 talks

- Robert Kelly on why [platforms must be small, regardless of their size](https://www.conf42.com/Platform_Engineering_2024_Robert_Kelly_size_small_platforms), the same event.
- Cansu Kavili Ornek and Val Yonchev on [Team Topologies applied to platform engineering](https://www.conf42.com/Platform_Engineering_2024_Cansu_Kavili_Ornek_Val_Yonchev_topologies_principles_engineering).
- Vaibhav Chopra on [optimising your platform cost](https://www.conf42.com/Platform_Engineering_2023_Vaibhav_Chopra_optimise_your_platform_cost) at Conf42 Platform Engineering 2023.

[Watch Krzysztof Halasa's talk](https://www.conf42.com/Platform_Engineering_2024_Krzysztof_Halasa_1mln_worth_change)

[Watch the talk on YouTube](https://youtu.be/DMUaFNGxyCI).

## Watch the talk

[Platform Engineering - a 1 mln $ worth change](https://www.conf42.com/Platform_Engineering_2024_Krzysztof_Halasa_1mln_worth_change) at Conf42 Platform Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

# Agile got Scrum; Vishnu Vardhan Chikoti proposes Arctic for SRE

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/sre2021/arctic-sre-adoption-framework

In short: Vishnu Vardhan Chikoti (Fanatics) at Conf42 Site Reliability Engineering 2021 on Arctic, an SRE adoption framework built on visibility and accountability

Ask five people what SRE is and you get availability, golden signals, ops automation, infrastructure automation, or simply a new title for production support. At Conf42 Site Reliability Engineering 2021, Vishnu Vardhan Chikoti, Senior SRE Manager at Fanatics and co-author of Hands-On Site Reliability Engineering, argues that enterprises need what agile teams got from Scrum and Kanban: a framework. He calls his Arctic, and it rests on two pillars, visibility and accountability.

Worth knowing before you press play: by his own account the framework was freshly conceptualised and not yet used in any enterprise. This is a proposal to seed discussion, not a case study, and the goal-setting part promised in the abstract does not get much airtime.

## Why would SRE need a framework?

His starting point is the pile of questions every transformation hits. How is SRE different from ITIL, or from DevOps? How do we structure teams? Is capacity planning already done during performance testing? Can a service have several SLOs, and is it fine to measure only critical services? Books, videos and blogs answer these one at a time. A framework, in the Spring Boot or Scrum sense, gives you the basic structure to build on so each enterprise does not reinvent the plan before starting.

## Visibility: what is actually in place?

The first pillar is an honest inventory, because most organisations already do some SRE practices under other names (often via ITIL or product engineering standards), and nobody needs to boil the ocean on day one. Arctic sorts it into three lists:

- **Practices**: monitoring, observability, SLOs, measured SLIs and error budgets, incident response and management, blameless postmortems, change and release management, toil elimination, capacity planning, infrastructure automation, AIOps, ChatOps, chaos engineering, security, regulatory compliance.
- **Tools and platforms**: alerting, alert correlation, on-call, runtime platforms such as Kubernetes or OpenShift, ticketing, self-healing, CI/CD, backup and recovery, patching, fault injection, even natural language understanding so a chat bot treats restart, reboot and bounce as the same request.
- **Policies and procedures**: incident management, change management, error budget policy, and an SRE onboarding procedure.

On the monitoring versus observability argument he offers a tidy image:

> "monitoring is the microscope and observability is the slide under the microscope"

Vishnu Vardhan Chikoti said that at Conf42 Site Reliability Engineering 2021, as part of a list that treats tracing, logging and metrics as the raw material monitoring depends on.

Visibility also covers the value a transformation delivers, measured rather than asserted: toil eliminated, and reductions in MTTA, MTTD, MTTI, MTTR and MTBF, faster closure of postmortem action items, and fewer SLO breaches and exhausted error budgets.

## Accountability: who owns what?

The second pillar is structure. He walks through central SRE, SRE split by function (infrastructure, data, a tools team that integrates vendor and in-house tooling), embedded SREs in product teams, and federated SRE for large organisations, where each vertical runs its own team. His rule for the federated case: tooling can vary, but culture, principles, policies and procedures stay standard.

Then the roles nobody writes down. Who decides which services onboard first, and who does the onboarding? How does SRE hear about a business launch that ships as a flag flipped in a UI rather than a release? Who has the final word when SRE teams have conflicting priorities?

## What goes with it, and what to avoid?

Arctic is meant to sit next to other frameworks: Scrum for an SRE tools team, Kanban for teams juggling interrupts and engineering work, Microsoft's SPACE framework for measuring developer experience, design thinking and design sprints for new dashboards or practices. He also flags the chicken-and-egg problem of an incident knowledge base nobody uses until it has enough in it.

Hiring needs evangelists, strategists and specialists, not one mythical SRE who knows everything. And three things to avoid: bandwagon tool choices, over-engineering past the SLO (100% is the wrong target), and running traditional and SRE policies side by side after the switch.

> "There's no need to do something because someone else is doing."

## Who should watch

Engineering managers and SRE leads planning an adoption, or halfway through one and wondering what they missed. The visibility checklist alone makes a decent maturity self-assessment.

Pair it with two other talks from the same conference: [Cristina Buenahora Bustamante on evangelising a culture of ownership](https://www.conf42.com/Site_Reliability_Engineering_2021_Cristina_Buenahora_Bustamante_evangelizing_culture_ownership) and [Joshua Arvin Lat on pragmatic SRE on Kubernetes](https://www.conf42.com/Site_Reliability_Engineering_2021_Joshua_Arvin_Lat_Pragmatic_Site_Reliability_Engineering_Kubernetes). For the toil line item, [Mandi Walls on automation and toil](https://www.conf42.com/Site_Reliability_Engineering_2021_Mandi_Walls_automation_toil).

[Watch Vishnu Vardhan Chikoti's talk](https://www.conf42.com/Site_Reliability_Engineering_2021_Vishnu_Vardhan_Chikoti_enterprise_SRE_adoption_framework)

[Watch the talk on YouTube](https://youtu.be/fab-dLCsNOQ).

## Watch the talk

[Enterprise SRE adoption framework](https://www.conf42.com/Site_Reliability_Engineering_2021_Vishnu_Vardhan_Chikoti_enterprise_SRE_adoption_framework) at Conf42 Site Reliability Engineering 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

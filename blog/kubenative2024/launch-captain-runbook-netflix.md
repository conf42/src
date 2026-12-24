# Every critical launch needs a captain, and the captain needs a runbook

Conf42 Blog, 2026-12-11. https://www.conf42.com/blog/kubenative2024/launch-captain-runbook-netflix

In short: Ramneet Bhatia (Netflix) at Conf42 Kube Native 2024 on the launch captain role behind Netflix paid sharing - readiness checks, runbooks and launch rooms

When a launch touches most of your users and a lot of revenue, the most dangerous assumption in the room is that someone else is watching the dashboard. At Conf42 Kube Native 2024, Ramneet Bhatia, Senior Software Engineer at Netflix, distils the lessons from captaining the launch of paid sharing into a playbook: name one launch captain, give them a runbook that holds everything, and run the day off it.

This is a process talk, not a Kubernetes one, and it is all the more useful for that. Any engineer who has been on a big launch call will recognise the failure modes this playbook is designed against.

## Why one person, and not a committee?

Bhatia defines a critical launch by three traits: large-scale user and revenue impact, high visibility with senior leadership tracking it closely, and a huge cross-functional effort. Spreading ownership across a few key stakeholders sounds safe, but the talk warns it invites diffusion of responsibility, the bystander effect, where people are less likely to act because others are around.

The fix is a dedicated launch captain with two jobs: launch readiness and smooth execution, and being the focal point of communication for every partner team and leadership. At Netflix that is usually a senior engineer, but Bhatia says it can be anyone close to the solution who understands the feature, the business impact and the systems involved, and who can picture the launch from the seat of a user, a customer service agent, an engineer and a data scientist.

## Decide what good looks like before the traffic arrives

The captain starts weeks ahead, while the rest of the team is heads down on building and testing. The work rests on three pillars: strategy, collaboration and communication. Strategy means a launch plan, the metrics that signal progress, and a mental model of what those metrics should look like on a good day, so the strange trend stands out on launch day instead of being argued about.

Pre-launch, that turns into concrete steps. Weekly readiness checks can be as light as an async Slack check-in where every team reports on-track or names the blocker. A launch accountability matrix lists the engineering and product point of contact for each domain. Launch dashboards get a high-level view plus troubleshooting views, and should answer the obvious questions (how many users signed up, how many bought) before anyone asks. Collaboration covers the unglamorous dependencies, such as getting customer service knowledge base articles and FAQs updated in time.

## The runbook is the source of truth

The runbook template is worth stealing: the feature overview, the teams and their contacts, the accountability matrix, a pre-launch checklist (go/no-go from every stakeholder, configurations to enable, systems to pre-scale, teams to notify), launch day steps with a validation for each one, the monitoring dashboards, mitigation and rollback scenarios, and a post-launch section for metrics, open issues, tech debt and learnings.

The rule behind it is blunt. "Critical launches get intense. So always assume you will likely not recall all the minor details at the right time," Ramneet Bhatia said at Conf42 Kube Native 2024. Writing rollback scenarios down in advance means nobody brainstorms a rollback at the worst possible moment. The final runbook gets reviewed with the extended team, and calendar invites mark who must be present and which metrics they own.

## Running the launch room

High-impact launches ramp: a small percentage of users first, widening over hours or days. Early on, with little traffic, the captain spot-checks the first successes and failures, records them, and computes success and failure rates as a baseline, since those percentages should hold roughly steady as traffic grows.

When an anomaly appears, the captain pulls in the relevant teams to judge severity and impact, then tells the wider group whether it is a launch blocker, critical or major. Critical and major issues go into the runbook as under investigation with an owner. A blocker gets a smaller group in a separate war room, so the main room keeps its focus. When opinions conflict, Bhatia wants the captain to hear dissent and, without consensus, make the call while stating the risks and trade-offs. The day ends with a status update, an agreed support model for the late hours, and a thank-you note telling people to rest.

Post-launch, the team moves from active watching to automated alerts, tunes the pageable and email alerts, follows up on open issues and runs a retrospective.

## Who should watch

Senior engineers about to own their first big rollout, tech leads who keep ending up as the de facto coordinator, and SREs who want launch days to look more like a rehearsed procedure than an incident. It is short on Netflix-specific numbers and long on a checklist you can use next week.

## Related Conf42 talks

- Rakshay Pawar on [guardrails that outlive the rollout](https://www.conf42.com/Feature_Flags_2026_Rakshay_Pawar_guardrails_rollout_risk) at Conf42 Feature Flags 2026.
- Julie Gunderson on [postmortems and blameless culture](https://www.conf42.com/Chaos_Engineering_2021_Julie_Gunderson_postmortem_continuous_learning_blameless_culture) at Conf42 Chaos Engineering 2021, for the retrospective end of the launch.
- Anurag Gupta on [generative AI to fix runbooks](https://www.conf42.com/Incident_Management_2023_Anurag_Gupta_generative_ai_fix_runbooks) at Conf42 Incident Management 2023.

[Watch Ramneet Bhatia's talk](https://www.conf42.com/Kube_Native_2024_Ramneet_Bhatia_engineering_launches_highimpact_leadership)

[Watch the talk on YouTube](https://youtu.be/0CatCDwWmbk).

## Watch the talk

[Leading High-Impact Engineering Launches](https://www.conf42.com/Kube_Native_2024_Ramneet_Bhatia_engineering_launches_highimpact_leadership) at Conf42 Kube Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

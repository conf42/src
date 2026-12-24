# A bad system beats a good engineer, so debrief the system

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/ce2021/debriefs-fix-the-process-not-people

In short: Amir Shaked (PerimeterX) at Conf42 Chaos Engineering 2021 on building a learning culture with blameless debriefs, checkpoints and process fixes

An engineer merges failing code to main late at night, sure it won't reach production until morning. Then an autoscaling event deploys it anyway. Amir Shaked, Senior VP R&D at PerimeterX and, by his own description, an experienced breaker of production environments, used that incident at [Conf42 Chaos Engineering 2021](https://www.conf42.com/Chaos_Engineering_2021_Amir_Shaked_learning_culture) to show how his team built a learning culture around debriefs. The core idea: fix the process, because fixing people doesn't work.

PerimeterX sells web app protection as a service, running on about 15,000 cores and 300 microservices. In a business where the threat changes constantly, being able to ship quickly is part of the product. The goal Shaked set was rapid deployments, zero downtime, and every mistake made once so the team learns, but never twice.

## Where the team started

The starting point was not great. Code and configuration changes kept causing the same kinds of production failures, and the system was too sensitive to incidents in the underlying cloud. Worse was fear of judgment: every attempt to dig into an issue met pushback along the lines of why so many questions, don't we trust our people? Shaked's view is that people who feel judged underperform, and a team like that cannot learn. "A bad system will beat a good person every time," Shaked said at Conf42 Chaos Engineering 2021.

## The late-night merge that deployed itself

Back to the merge. Earlier that week a DevOps engineer had added a process that deployed that service from main whenever it needed to autoscale. That night traffic rose, new instances came up and they ran the buggy code. You could spend the debrief asking why the engineer merged failing code, or why the autoscaling hook was added. Shaked's point is that both miss the real flaw: an engineer could merge into what was effectively production without knowing it. The fix was a rule everyone understands, main branch equals production for every service, and that changes how people merge.

## How a debrief runs

The process has four steps: the incident, the immediate fix, a debrief 24 to 72 hours later (depending on how much sleep people lost), and a checkpoint two weeks after that to review the action items. As the culture matures, teams start opening incidents for minor things just to learn from them, which he calls a healthy stage to reach.

The meeting starts with a detailed timeline from the moment the problem really began, when the code was merged or the third-party provider started failing, not from the first customer complaint. Then the impact, in cost, customers affected and complaints, so everyone understands why the team is spending time on it. Then two leading questions with fixed targets. Did we identify the issue in under 5 minutes? Did we fix it in under an hour, or under 10 minutes, or did it resolve itself? Any no means working out what to change or build so the answer becomes yes. Shaked says this simple framing drove a big culture change over time, because it is about the system, not whoever caused today's incident.

## What made it stick

Two problems kept coming back: lack of trust in a new manager's process, and action items that were never done. For the second, Shaked labels every Jira ticket from a debrief and reviews all of them monthly, on top of the checkpoints. For the first, the team publishes debriefs widely across the company, with what happened and what will change. Being that open also brings in people who spot gaps the debrief missed.

His four rules for the meeting: avoid blame altogether and stop it politely when it starts; go easy on the why questions, which can sound like judgment; be consistent; stay calm.

## The engineering lessons

The learnings list is worth the video on its own. Gradual rollout is a great tool but not a silver bullet. A crisis-mode process matters. Feature flags let the team disable a feature instead of rolling back many services, sometimes thousands of containers, which also shows quickly whether the code is to blame at all. Avoid in-place changes in tightly coupled microservices: add the new behaviour, verify it, then remove the old one. Look 10x ahead for breaking points. Treat config as code.

## Who should watch

Engineering managers trying to bring in postmortems against pushback, and anyone whose retros end with a name rather than a ticket. It is a short talk, heavy on process and light on tooling.

## Related Conf42 talks

- Pranjal Deo on [blameless postmortem culture](https://www.conf42.com/Chaos_Engineering_2021_Pranjal_Deo_postmortem_culture_blameless) at the same event.
- Julie Gunderson on [postmortems and continuous learning](https://www.conf42.com/Chaos_Engineering_2021_Julie_Gunderson_postmortem_continuous_learning_blameless_culture) at Conf42 Chaos Engineering 2021.
- Christopher Harrison on [changing culture, not just tools](https://www.conf42.com/DevOps_2023_Christopher_Harrison_change_culture__not_just_tools) at Conf42 DevOps 2023.

[Watch Amir Shaked's talk](https://www.conf42.com/Chaos_Engineering_2021_Amir_Shaked_learning_culture)

[Watch the talk on YouTube](https://youtu.be/7Sg3etadb4w).

## Watch the talk

[Creating a learning culture](https://www.conf42.com/Chaos_Engineering_2021_Amir_Shaked_learning_culture) at Conf42 Chaos Engineering 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

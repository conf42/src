# Your output swings like Serena Williams' form, and data can show why

Conf42 Blog, 2026-12-13. https://www.conf42.com/blog/quantum2024/developer-performance-moneyball-causal-ai

In short: Alex Harris (Adadot) at Conf42 Quantum Computing 2024 on treating developer performance like sports analytics, with causal AI finding what speeds teams up

Ask a developer how consistent their output is and they'll say pretty steady. At [Conf42 Quantum Computing 2024](https://www.conf42.com/Quantum_Computing_2024_Alex_Harris_strokes_keystrokes), Alex Harris, co-founder and CEO of Adadot, argues that the data says otherwise: developer performance has the same violent ups and downs as an elite athlete's, and it should be coached the same way, with data the developer owns.

This is a founder talk with a product demo of Adadot in the second half, and despite the event name there is no quantum in it. It is a Moneyball argument for engineering teams.

## Do nerds and jocks really have the same performance curve?

Harris starts with the 90s movie trope: the jocks and the nerds sit at different tables. Then he turns to the data. Most people imagine athletic progress as a smooth curve from beginner to advanced. The real record, even for Serena Williams, is a jagged sequence of peaks and drops.

Developers look the same once you chart how much code they commit and how much of it reaches production error free. The gap between a good month and a bad one, he says, can be ten times. "If you ask most developers, they will assume they have a very kind of steady flow, but in reality they have massive ups and downs," Alex Harris said at Conf42 Quantum Computing 2024.

## Why are engineering teams flying blind?

Sports figured this out a while ago. Harris quotes coaching surveys: over 50% of coaches use performance analysis tools to share video clips with other coaches and staff, about 68% collate quantitative game data, just under half use live coding analysis during games and roughly 40% get a written match report with statistics.

Engineering, by comparison, runs retros on impressions. Marketing has Google Analytics, sales has Salesforce; engineers ask what made them faster or slower and answer from memory. He puts the cost at about $60 billion of engineering productivity wasted in the US every year.

## Why hasn't anyone solved this already?

Three reasons, and they are the most transferable part of the talk:

- **Breadth.** Coding is a small slice of the job. Scoping, planning and requirements work is mostly invisible to data capture.
- **Framework sprawl.** There are about 21 broad engineering frameworks (agile, scrum, Kanban and friends), and no team runs any of them in pure form.
- **Adoption.** If developers don't love the tool, it's dead. A monitoring tool for managers is the fastest route to that.

## How does Adadot turn signals into advice?

It pulls from GitHub and GitLab, Jira, Google Workspace or Outlook calendars, and Slack, because many causes of bad code aren't code: no focus time, poor scoping, review queues. For each developer it runs seven models of what drives positive momentum, averages the best three, and repeats that daily to produce personal recommendations. Teams turn those into missions with three difficulty levels and earn badges for completing them.

The privacy design is the bit to note. Individuals see their own data; managers see only the team aggregate. Harris pitches it as ammunition for the developer, for promotion conversations or checking whether a new hire is ramping up, and explicitly not as a way for a boss to check who's slacking.

The demo shows the three pillars (work, collaboration, well-being), sprint re-scoping, ticket distribution, review bottlenecks and focus-time tracking. It ends on a lead-time feature that builds a per-team causal AI model of what actually shortens lead time, meetings and review pickup included.

## Who should watch

Engineering managers who suspect their retros run on vibes, and developers who want numbers for their next promotion conversation. If you want an independent study of developer productivity metrics, this isn't it: it's one vendor's approach, presented by its CEO.

## Related Conf42 talks

- Christian Denich and Robert Hoffmann: [Forget Developer Platforms, Think Developer Productivity!](https://www.conf42.com/Cloud_Native_2024_Christian_Denich_Robert_Hoffmann_developer_productivity_platforms)
- Edidiong Asikpo on [closing the developer experience gap](https://www.conf42.com/Kube_Native_2023_Edidiong_Asikpo_closing_developer_experience_gap) in Kubernetes development.
- Mahesh Venkataraman on [causal reasoning for observability](https://www.conf42.com/Chaos_Engineering_2021_Mahesh_Venkataraman_spatio_temporal_causal_uncertainty_observability).

[Watch the talk on YouTube](https://youtu.be/UE0kRWODmOQ).

## Watch the talk

[Strokes vs Keystrokes: Using Causal AI to help uncover the similarities between athletic and developer performance](https://www.conf42.com/Quantum_Computing_2024_Alex_Harris_strokes_keystrokes) at Conf42 Quantum Computing 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

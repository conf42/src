# Psychological safety in SRE teams can be measured, and it drops fast

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/sre2023/measure-psychological-safety-in-postmortems

In short: Florian Hoeppner, Marco Torre and Alexander Schaper (Accenture) at Conf42 Site Reliability Engineering 2023 on measuring psychological safety in SRE retros

A team that was doing well had a data leak, and within one retrospective its psychological safety score fell off a cliff, with finger pointing at the two people supposedly responsible. At Conf42 Site Reliability Engineering 2023, Florian Hoeppner, Marco Torre and Alexander Schaper of Accenture showed that drop on a chart, then walked through how the team recovered, making the case that culture in SRE teams can be measured, not just discussed.

The three bring different angles: Hoeppner covers SRE tech strategy, Torre is an SRE subject matter expert, and Schaper leads Accenture's psychological safety capability. The result is one of the few culture talks that comes with a dataset.

## Why does SRE need psychological safety at all?

Hoeppner sets the scene: most companies run two operating models side by side (waterfall, ITIL and large on-prem teams next to cloud, agile, DevOps and SRE squads), responsibilities keep shifting towards cloud providers, and smaller batches mean more changes hitting production. In that setting, communication across silos is how problems get found.

Torre brings in Amy Edmondson's definition: psychological safety is the belief that you won't be punished or humiliated for speaking up with ideas, questions, concerns or mistakes. SREs are paid to raise uncomfortable concerns about reliability with the business and architects. He also links it to SLOs and error budgets, which only work if a team feels safe taking calculated risk in production.

They contrast the traditional and SRE approaches across four dimensions: blame (finger pointing versus taking responsibility without fear), mistakes (hidden versus discussed openly), feedback (critical versus focused on learning), and management (micromanaged versus trusted). Structure matters too. When a team owns something end to end, there is less "it's networking" and fewer people outside the team to blame.

The research numbers they cite: 76% more engagement, 11 times more innovation, 50% higher productivity, and a 67% higher probability that employees apply a newly learned skill when they feel psychologically safe. That last one matters most for anyone rolling out SRE, a new role that asks everyone to learn new skills.

## How do you measure something this soft?

Schaper's answer is a survey tool Accenture uses called the Insight Scan. "It's 15 questions that generates real time data on team level psychological safety and motivation," Alexander Schaper said at Conf42 Site Reliability Engineering 2023. It tracks factors such as courage, vulnerability and accountability, and places a team on a two-axis map of psychological safety and intrinsic motivation, with four zones:

- **Fear**: teams freeze or take irresponsible risks, and leaders have to hold them accountable.
- **Apathy**: disengaged, struggling to do their job.
- **Comfort**: comfortable, but not stretched.
- **Flow / learning**: high on both axes; they take accountability themselves, learn from mistakes and communicate proactively.

## What happened to the team in the case study?

The team was a product engineering group under pressure from growing pandemic-era online sales. Over a 12-week journey it ran three or four data-driven retrospectives and postmortems, anonymous where it counted, using online whiteboards. The 12 weeks are deliberate: the research they draw on says teams internalise new behaviours after repeating them for about three months.

After the data leak, the facilitated retrospective asked which ways of working led there, how much the team wanted to own the decision, and what each individual could do better. Courage, vulnerability, inclusion and collaboration were the low scores. The fixes were partly tactical (tighter feedback loops, visualising risks in tickets) and partly about leadership framing uncertainty. The team returned to the flow zone.

Then it dropped again, this time into apathy, with no incident at all, just a change of strategy. Schaper's point is that psychological safety is not something that stays once you've achieved it; a leader's words or a shift in direction can move it.

## What should a retro look like?

Their best practices: anchor the conversation in anonymous, team-level data, not who said what; bring a neutral facilitator, especially when the low safety comes from the leader; let people comment anonymously instead of expecting them to unmute; leave with specific improvement ideas and named owners; and start with micro-actions, such as committing to raise one concern in the next postmortem.

Across their projects the slides report psychological safety up 30% on average, motivation up 57%, and two in three teams reaching the flow zone in about 12 weeks, with the biggest gains in purpose (+54%), relatedness (+45%), accountability (+44%) and courage (+37%). Hoeppner closes on the enterprise view: transformations stall when people don't feel safe enough to take risks, and SRE, still new in most companies, is exactly that kind of transformation.

## Who should watch

SRE managers whose postmortems have turned into quiet blame sessions, and leaders rolling out SRE across an organisation. Note that the measurement tool is Accenture's own; the practices around it are transferable.

## Related Conf42 talks

- Julie Gunderson on [blameless postmortems and continuous learning](https://www.conf42.com/Chaos_Engineering_2021_Julie_Gunderson_postmortem_continuous_learning_blameless_culture) at Conf42 Chaos Engineering 2021.
- Matty Stratton on [the psychology of chaos engineering](https://www.conf42.com/Chaos_Engineering_2020_Matty_Stratton_psychology) at Conf42 Chaos Engineering 2020.
- Kyle Shelton on [risk-averse culture](https://www.conf42.com/Chaos_Engineering_2024_Kyle_Shelton_risk_averse_culture) at Conf42 Chaos Engineering 2024.

[Watch Florian Hoeppner, Marco Torre and Alexander Schaper's talk](https://www.conf42.com/Site_Reliability_Engineering_2023_Florian_Hoeppner_Marco_Torre_Alexander_Schaper_open_communication)

[Watch the talk on YouTube](https://youtu.be/uBVxIThRnMs).

## Watch the talk

[The Importance of Open Communication in Site Reliability Engineering](https://www.conf42.com/Site_Reliability_Engineering_2023_Florian_Hoeppner_Marco_Torre_Alexander_Schaper_open_communication) at Conf42 Site Reliability Engineering 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

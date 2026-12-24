# Chaos war games at Vodafone UK start by pulling a cable

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/ce2024/war-games-start-by-pulling-a-cable

In short: Gabor Gerencser (Vodafone UK) at Conf42 Chaos Engineering 2024 on running chaos war games, from tabletop exercises to full environment drills

A chaos war game is a fire drill for your software and the people who run it, and the first one should be boringly simple. Gabor Gerencser, Tech Lead in the performance and chaos engineering team at Vodafone UK, used his [Conf42 Chaos Engineering 2024 talk](https://www.conf42.com/Chaos_Engineering_2024_Gabor_Gerencser_war_games) to share how Vodafone runs them: tabletop exercises first, environment-based games later, and a pile of lessons on participants, goals and reporting.

## Why war games, and how do you sell them?

Gabor frames chaos in terms of knowns and unknowns. Known knowns you can plan for, resilience patterns such as circuit breakers cover some of the uncertainty, and the unknown unknowns are the ones that catch you completely off guard. Like firefighters training in purpose-built buildings, teams practise simulated incidents to find weak spots in communication, processes and knowledge before a real incident does it for them.

First you need to know your current state, with observability and metrics such as MTTR, incident counts, defect numbers and code quality. Then you need stakeholders on board, and they care about revenue and customer satisfaction. His back-of-envelope example: 100 users each generating £1,000 an hour is £100,000 an hour at risk; make it 1,000 users and you are at a million. War games cost preparation time, environments and sometimes licences, and he argues the benefit outweighs it.

## Tabletop or environment-based?

**Tabletop war games** are the cheap way in: people around a table, in person or online, going through scenarios. The slides put them at one to two hours, no environment needed, six to 30 participants. Vodafone's largest had about 15 and it worked well. They expose gaps in process, knowledge, communication, documentation and architecture. Gabor suggests not recording them, so people speak openly; have a scribe take notes instead. Vodafone uses a PowerPoint deck, warms up with simple puzzles such as guessing a missing word in an acronym like MTTR, and builds up to TV show formats.

**Environment-based war games** cost more: dedicated environments, longer preparation, a briefing and a longer retrospective. The slides give six to eight hours. They range from focused games with a few teams to full end-to-end ones with 20 to 30 people. Production war games need maturity: if your incident numbers are not already low, stay in a test environment. Vodafone mostly uses Chaos Toolkit plus manual steps, so it is far from fully automated. Simulate the outside world too: before one game they analysed how they talk to third-party suppliers and wrote response templates to play the supplier's part.

## Make it fun, keep it safe

Gamification does a lot of work. Time limits, people against people or teams against teams, a leaderboard, prizes, and random event cards in the style of a board game: the CI/CD pipeline is broken while you have a P1 to fix, or the chat tool is down, so how do you coordinate now? Just keep it safe, keep it blameless, make clear it is a simulation, and have a rollback plan for whatever the game breaks.

## Lessons from Vodafone's games

The headline lesson fits on a sticker. "Keep it simple, just pull a cable," Gabor Gerencser said at Conf42 Chaos Engineering 2024. Kill an ECS instance in the AWS console; you do not need automation to start. Vodafone once planned an ambitious scenario, ran late on preparation and had to scale back to make the deadline, because complexity is not your friend.

More from the list:

- Start with common scenarios such as a slow API response, which works for almost any system and naturally leads to circuit breakers.
- Do not test known issues. Fix them first.
- Make it production-like, ideally with production-like traffic, but do not let missing load block you; a database failover needs none.
- Train people before the game, never put people without production knowledge into a production game, and name backup participants because people get ill and go on holiday.
- Every game needs a host and a scribe. Swap roles: let a developer play SRE.

## Delivering and publicising results

Findings only count if they get fixed. Vodafone writes a report for every game (TLDR, summary, description and improvement areas with impact, probability and recommended actions), tracks each item until it ships, and retests so a fix stays fixed. Credit the participants by name, and share results beyond the team.

## Who should watch

Anyone asked to start game days or war games with no budget and a sceptical audience. It is practical and process-heavy, with no tooling demo, and full of details you can reuse in your first session.

## Related Conf42 talks

- Long Zhang and Kristina Kondrashevich on [a capture-the-flag chaos game day at Electrolux](https://www.conf42.com/Chaos_Engineering_2024_Long_Zhang_Kristina_Kondrashevich_organization_fun_continuous), from the same event.
- Kyle Shelton on [chaos engineering in a risk-averse culture](https://www.conf42.com/Chaos_Engineering_2024_Kyle_Shelton_risk_averse_culture), from the same event.
- Julie Gunderson on [postmortems and blameless culture](https://www.conf42.com/Chaos_Engineering_2021_Julie_Gunderson_postmortem_continuous_learning_blameless_culture) at Conf42 Chaos Engineering 2021.

[Watch the talk on YouTube](https://youtu.be/cN5n-D7XKjw).

## Watch the talk

[Chaos engineering war games – prepare for the unexpected](https://www.conf42.com/Chaos_Engineering_2024_Gabor_Gerencser_war_games) at Conf42 Chaos Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

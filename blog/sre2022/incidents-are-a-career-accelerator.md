# Run towards the fire - incidents are the fastest way to grow engineers

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/sre2022/incidents-are-a-career-accelerator

In short: Lisa Karlin Curtis (incident.io) at Conf42 Site Reliability Engineering 2022 on incidents as the fastest way to level up engineers, if everyone can join in

The fastest way to become a senior engineer may be to lurk in incident channels. At Conf42 Site Reliability Engineering 2022, Lisa Karlin Curtis, Product Engineer and employee number two at incident.io, explained how incidents accelerated her own career, what exactly they teach, and how teams can stop keeping those lessons inside a small group of heroes.

## The day she learned what a query plan was

The story that opens the talk is from her early days at GoCardless. The API, effectively the whole product, slowed to a crawl. One endpoint was sending a query to a large Postgres database whose query plan had flipped from expensive-but-manageable to unmanageable, with no recent change to blame. No statement timeout meant the database kept grinding long after the caller had given up. A subtle query change brought back the good plan. She watched from the sidelines taking notes, and afterwards asked a colleague what a query plan was.

That pattern repeated. The step changes in her ability to handle bigger problems and reason about tradeoffs came from incidents she took part in or watched, and she made senior faster than she expected.

## What do incidents actually teach?

Five things, in her telling.

- **They broaden your horizons.** Engineers live among black boxes: languages, frameworks, databases. "Incidents force you to open the black boxes around you, peek inside and learn just enough to solve the problem," Karlin Curtis said at Conf42 Site Reliability Engineering 2022. After that outage she read up on query plans, and it paid off in the next query plan incident and in writing code that scaled the first time. Incidents also ignore team boundaries, which teaches the wider system faster than any architecture diagram.
- **They teach graceful failure.** The key follow-up was statement timeouts on every database call: you do not need to know which query will be bad, only that one will be. She also heard the options the responders discussed and discarded, and why.
- **They teach debuggability.** Useful logs and metrics come from empathy for whoever will debug this later, and that is built from pattern matching on past incidents.
- **They build your network.** Stress forges connections quickly. Most of the non-engineering people she knew at GoCardless she met during incidents, which later gave her a friendly face in support, sales or risk.
- **They let you learn from the best.** Big incidents pull in the people with the most context, who are otherwise too busy to shadow.

## How do you make incidents accessible?

At GoCardless she could open any incident channel. Many teams run private, invite-only channels, so juniors who want to watch never know an incident is happening, or an in-group handles everything and newcomers, even senior ones, struggle to get in. Her fixes:

- **Declare lots of incidents.** A low bar means more practice, so the response is smooth when a big one arrives, and more learning opportunities.
- **Encourage everyone to participate.** Public channels by default. Twenty people in a minor incident is too many, but a few juniors tagging along is fine; they can ask someone not actively responding, or save questions for afterwards. Read debriefs, attend reviews, and give new joiners a list of the best past write-ups.
- **Show your working.** Post the commands you ran and the theories you disproved, even when you are alone in the channel at 10 p.m. talking to yourself. It protects you from false memories and teaches everyone reading.
- **Watch out for heroes.** The engineer who quietly fixes everything burns out and takes the learning away from everyone else.

Her closing line for the heroes: "If you think that you get a lot of recognition for resolving incidents, imagine how much you'll get for leveling up your whole team so they can do the same."

## Who should watch

Engineering leads deciding whether incident channels should be public, and juniors wondering if it is okay to watch. It is, and the talk tells you how to do it without getting in the way.

## Related Conf42 talks

- Ramón Medrano Llamas on [postmortem culture at Google](https://www.conf42.com/Site_Reliability_Engineering_2022_Ramon_Medrano_Llamas_postmortem_culture_google), also at SRE 2022.
- Kurt Andersen on [a learning team case study](https://www.conf42.com/Site_Reliability_Engineering_2022_Kurt_Andersen_learning_team_casestudy).
- Einat Mahat on [on-call heroes and effective practices](https://www.conf42.com/Incident_Management_2023_Einat_Mahat_oncall_heroes_effective_practices) at Conf42 Incident Management 2023.

[Watch Lisa Karlin Curtis's talk](https://www.conf42.com/Site_Reliability_Engineering_2022_Lisa_Karlin_Curtis_incidents_levelup_teams)

[Watch the talk on YouTube](https://youtu.be/10FK7iL9u18).

## Watch the talk

[Using incidents to level-up your teams](https://www.conf42.com/Site_Reliability_Engineering_2022_Lisa_Karlin_Curtis_incidents_levelup_teams) at Conf42 Site Reliability Engineering 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

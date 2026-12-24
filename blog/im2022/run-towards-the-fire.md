# Run towards the fire - incidents are the fastest way to grow engineers

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/im2022/run-towards-the-fire

In short: Lisa Karlin Curtis (incident.io) at Conf42 Incident Management 2022 on why incidents speed up careers and how to open them up to the whole team

Lisa Karlin Curtis, Technical Lead at incident.io, made senior faster than she expected, and when she looked back at why, the pattern was incidents. At Conf42 Incident Management 2022 she made the case that incidents are the densest learning an engineer gets, and that most teams quietly lock their juniors out of them.

The story that opens the talk is a good one. Early in her career at GoCardless, the API slowed to a crawl. One endpoint kept timing out, so the team disabled it to get the system back. The real cause turned out to be Postgres switching the query plan for one query from expensive-but-manageable to not manageable at all; a subtle change to the query pushed the database back to the old plan. She watched from the sidelines taking notes, and afterwards asked a senior engineer on her team what a query plan was.

## What does an incident actually teach you?

She lists six things, and each one comes back to that API outage.

**Incidents broaden your horizons.** Engineers live among black boxes: languages, frameworks, databases. You learn the interface and move on, because otherwise nobody would ship anything. Lisa Karlin Curtis said at Conf42 Incident Management 2022: "Incidents force you to open the black boxes around you, peek inside and learn just enough to solve the problem." Reading up on query plans paid off. It was not their last query-plan incident, and she started writing code that scaled the first time instead of by trial and error in production.

**Incidents teach graceful failure.** A key follow-up was a statement timeout on every database call, so a bad query gets a few seconds and then gets cancelled. Cancelling queries on purpose sounds odd until the alternative is losing the whole API. You don't need to know which query will go bad, only that one eventually will. As she put it, "A degraded service is far better than a completely absent one."

**Incidents allow blue-sky thinking.** Disabling an entire endpoint is something you'd never do on a normal Tuesday, and in context it was the right call. Her comparison is a surgeon: nobody amputates by choice, only because the alternative is worse.

**Incidents make you better at observability.** She admits to shipping plenty of useless log lines and metrics. Good observability needs empathy for whoever is debugging at 2am, and the people who do it well are pattern-matching on incidents they've lived through.

**Incidents build your network.** She hadn't known the name of the account manager whose partners were worst hit, despite sitting on the product team that served partners. Most of the finance, risk, support and marketing people she knew at GoCardless, she met in incidents.

**Incidents let you learn from the best.** The people who get pulled into a bad incident are the ones everyone trusts with the hardest problems, and they are usually too busy to shadow any other way.

## How do you open incidents up to everyone?

GoCardless let anyone follow incident channels. Many teams don't: private channels by default, invite only, an in-group that handles everything while everyone else stays out of the way. Her four fixes:

- **Declare lots of incidents.** She calls it the single most impactful change to an incident process. A low bar means the process gets practised, so the big one runs like a well-oiled machine. The corollary: "the first step is to stop counting incidents." If more incidents look bad on a dashboard, nobody declares the small ones.
- **Encourage everyone to participate.** Public channels by default. Twenty people piling into a minor incident is too many, but most can take two or three juniors tagging along, who can save questions until it's resolved. Debrief documents and post-incident reviews count too, and a reading list of the best debriefs makes good onboarding.
- **Show your working.** Every command run and every theory disproved goes into the channel, even if that means a 10pm conversation with yourself. It helps the handover, and it teaches everyone else how you approached the problem.
- **Watch out for the hero.** The engineer who fixes things before anyone notices burns out, gets less credit as it becomes normal, and takes the learning away from the team. It's good job security and a bad team.

She does mention her employer's product as one way to keep incidents central and visible; the rest of the advice is tool-agnostic.

## Who should watch

Engineering managers deciding who gets into incident channels, and junior engineers wondering whether lurking in one is allowed. It is short and full of stories, with no slides of process diagrams.

Related talks: [Vanessa Huerta Granda on sharing incident findings effectively](https://www.conf42.com/Incident_Management_2022_Vanessa_Huerta_Granda_sharing_Incident_findings_effectively), [Einat Mahat on on-call heroes and effective practices](https://www.conf42.com/Incident_Management_2023_Einat_Mahat_oncall_heroes_effective_practices), and [Ramon Medrano Llamas on postmortem culture at Google](https://www.conf42.com/Site_Reliability_Engineering_2022_Ramon_Medrano_Llamas_postmortem_culture_google).

[Watch Lisa Karlin Curtis's talk](https://www.conf42.com/Incident_Management_2022_Lisa_Karlin_Curtis_incidents_levelup_your_teams)

[Watch the talk on YouTube](https://youtu.be/bNpJCMibGNI).

## Watch the talk

[Using incidents to level-up your teams](https://www.conf42.com/Incident_Management_2022_Lisa_Karlin_Curtis_incidents_levelup_your_teams) at Conf42 Incident Management 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

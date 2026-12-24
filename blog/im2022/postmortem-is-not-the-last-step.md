# Your postmortem report is not the finish line, it's the first draft

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/im2022/postmortem-is-not-the-last-step

In short: Vanessa Huerta Granda (Jeli.io) at Conf42 Incident Management 2022 on sharing incident findings in formats each audience will actually read

Most incident reviews end with a lovingly written document that goes to Google Drive to die. At Conf42 Incident Management 2022, Vanessa Huerta Granda, Solutions Engineer at Jeli.io, argued that the review is only half the work: the learnings change nothing until they reach the people who can act on them, and each of those people needs a different format.

She opens with her own history. Her team was running good retrospectives and learning plenty, but the recommendations went nowhere. Engineers pointed at reports full of error screenshots and timestamp timelines that never said what was actually needed, and the non-engineers couldn't see why any of it mattered - the company was still making money. Once the team started rewriting reports, adding abstracts, sending weekly updates and building cases for long-term fixes, the recommendations slowly started landing in quarterly plans. Not all incidents went away, but the loop of the same incidents over and over did.

## Why isn't a report in the drive enough?

Because availability is not readership. Vanessa Huerta Granda said at Conf42 Incident Management 2022: "having something available to me doesn't mean that I'm going to read it." Her inbox isn't at zero, and neither is anyone else's.

She leans on Jeli's Howie guide for the principle. In her words, "your work should not be completed to be filed. It should be completed so it can be read and shared across the business." The reasons to share go beyond tidiness: transparency, letting affected teams know about findings that touch them (part of a just culture), giving executives a TL;DR when you need buy-in, and covering everyone who missed the review because they were on PTO, heads-down, or busy with the next incident.

## Who is reading, and why?

Her analogy is the movies. Some people watch the full 120 minutes, some want a ten-episode podcast about it, some want a five-minute review before spending $12 on a ticket and another $12 on popcorn. Incidents have the same spread: engineers, managers who give context to others, executives who approve changes, technical and non-technical stakeholders, and outside parties such as customer support and the PR folks writing tweets while the site is down.

Each of them reads with a purpose: an action is requested, they need to know, it's an update, or you want to change their mind. Her example for the last one is gloriously specific: telling Jen's boss not to fire Jen, because the report shows it wasn't her fault.

## Six formats, from longest to shortest attention span

- **Report**: the most in-depth artifact, built around a narrative timeline told from several points of view, not a start-middle-end log. Written to be commented on, linked from PRs, and read asynchronously.
- **Abstract**: one or two paragraphs on what happened, why anyone should care and the contributing themes. Her personal favourite, and the one she sends to leadership. It is, she said, "your incidents elevator pitch."
- **Summary**: more context from the review meeting, action items with who suggested them, and key takeaways. When she shares one she tags people and tells them why it concerns them.
- **Recording**: the review call itself, best shared with timestamps (impact at minute ten, action items at minute 25). Good for responders who missed the meeting; leadership won't watch an hour of it, and that's fine.
- **Weekly update**: every incident analysed that week, each with its abstract, a link to the report and fields such as teams impacted. Great for large orgs with many incidents, where managers skim for their own technologies.
- **Presentation**: the chance to walk a wider audience through the timeline and the themes, tuned to whether the room is technical or business.

## From one incident to a case for change

The first five formats cover single incidents. The interesting part is what happens across many. She dislikes the postmortem that turns into an action items factory, where half the tickets will never be done and people lose faith in the process. With a sample size of one you can't propose a reorg; with a body of well-written reports you can spot macro trends and argue for structural change.

Her example: an organisation where only a few trusted people could declare an incident. As the company grew, that gate was delaying the response to high-impact incidents. Across many reports it showed up not as a root cause but as a contributing factor, so she took the case to engineering leadership, up to the CTO, with a checklist anyone can reuse: what is the suggestion, who needs to approve it, what do they need to see, what is it based on, what could go wrong, what is the end game, and who does the work. The team proposed trying it for a quarter and revisiting. It worked.

## Who should watch

Anyone who writes postmortems that nobody opens, and anyone running a learning-from-incidents programme who needs leadership to fund the follow-ups. It is short, practical and tool-light.

Pair it with [Lisa Karlin Curtis on using incidents to level up your teams](https://www.conf42.com/Incident_Management_2022_Lisa_Karlin_Curtis_incidents_levelup_your_teams), [Amir Shaked on creating a learning culture](https://www.conf42.com/Incident_Management_2022_Amir_Shaked_create_learning_culture), and [Andre Carvalho on getting insights through reports](https://www.conf42.com/Incident_Management_2023_Andre_Carvalho_insights_through_reports).

[Watch Vanessa Huerta Granda's talk](https://www.conf42.com/Incident_Management_2022_Vanessa_Huerta_Granda_sharing_Incident_findings_effectively)

[Watch the talk on YouTube](https://youtu.be/4MiJG3IPyWI).

## Watch the talk

[One more step in Learning from Incidents: Sharing incident findings effectively](https://www.conf42.com/Incident_Management_2022_Vanessa_Huerta_Granda_sharing_Incident_findings_effectively) at Conf42 Incident Management 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

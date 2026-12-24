# Most of incident response happens before the pager goes off

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/im2022/structured-incident-flow-wix

In short: Hila Fish (Wix) at Conf42 Incident Management 2022 on a structured incident flow, the qualities of an incident manager and day-to-day prep

In school, the theory went that listening in class gets you half of the exam prep for free. Hila Fish, Senior DevOps Engineer at Wix, applies the same idea to on-call at Conf42 Incident Management 2022: if you do the boring work on ordinary days and follow a structured flow on bad nights, incidents get shorter and you get more sleep. Fifteen years in tech, as she puts it, means a lot of production incidents.

## Can an incident really follow a structure?

Incidents are full of unknowns, which is exactly why she wants a fixed flow around them. Everything fails all the time, so the ad hoc, putting-out-fires mindset doesn't scale; a business mindset does, because downtime means lost data, lost revenue and breached SLAs. Her flow (credited to an OnPage article) has five pillars, each with questions to ask yourself while the alerts are still red:

- **Identify and categorise.** Do I understand the full extent of the problem? If not, gather more information before diving in. Can this wait for business hours? A 4am page for something minor means the severity or the runbook is wrong, so change it. Was I notified through the expected channel? Hearing about it from a user complaint rather than PagerDuty is a note-to-self to fix.
- **Notify and escalate.** Who needs to know during the incident (customer success when users are hit) and in general (teams that care about the system's health)?
- **Investigate and diagnose.** Focus on the relevant information, because the rest throws you off course. Prioritise root causes over surface symptoms: restarting the same service on the same server three times and going back to bed is a band-aid, not a fix.
- **Resolve and recover.** Pick the fastest fix that doesn't compromise the system's health and stability. If a night-time patch went in, the permanent fix is an action item.
- **Close.** Be an end-to-end communicator: tell the support teams it's resolved, and use them as a kind of QA in case users still see problems. Tune the alerts, update or write the runbook, and file the ticket that prevents the next one.

On postmortems she cites the Zeigarnik effect, from psychologist Bluma Zeigarnik: people remember more details of an ongoing task than of a finished one. So write the notes as soon as possible, and if there is no postmortem, still share the knowledge in a runbook or a daily brief.

## Who runs the war room?

Once more than three or four people are involved, someone has to be the incident manager: calm, dividing the work, and willing to send people away when their part is done, because too many people are too noisy. Her story here is a good one. New at a company, sitting quietly on a Zoom war room during a critical AWS issue, she watched everyone pull in different directions. She stepped in, took the incident manager role, handed out log checks, and asked someone to write down the startup order the application needed, since no runbook existed for it. Things started moving.

## What makes a good incident manager?

Her list: think on your feet, separate relevant from irrelevant information (the better you know the system, the easier that gets), operate under pressure, work methodically, be humble, keep a can-do approach, own what you escalated, communicate well, lead without authority, and care.

The pressure point comes with a second story. On her first on-call shift at another job, about 100 alerts filled the screen, so she called the engineer who'd been there two years. He stared at the wall of alerts, marvelled at how many there were, and froze. Her lesson: "stress is a symptom of being out of control, and collection of relevant data will help you decrease stress levels."

On humility she is blunt. Fixing it alone to be the hero misses the point; during an incident, she said, "it's not your time to shine." Escalating keeps the business healthy, and ownership means checking back ten or fifteen minutes later that the person you escalated to is actually on it.

## What does proactive look like?

After an incident: an on-call handoff summary in the team channel, postmortem notes, tickets that stabilise the environment, fixes for false-positive alerts (don't leave them for the next on-call, who will leave them for the next one), runbooks, candidates for self-remediation, and a write-up of how you reasoned it through.

Day to day: read every handoff, not just the one before your shift. Know the escalation contacts for services outside your own realm before 3am, not during it. Learn the architecture's weak spots and blast radius, learn the application flows so you can follow the logs along them, and know what your teammates and deployments changed in production. The pager will call you whether or not you made the change.

## Who should watch

Engineers new to on-call or about to run their first war room, and leads who want a checklist they can hand to the team. It's practical, structured and light on tooling.

Related talks: [Lisa Karlin Curtis on using incidents to level up your teams](https://www.conf42.com/Incident_Management_2022_Lisa_Karlin_Curtis_incidents_levelup_your_teams), [Kurt Andersen on the varieties of incident response](https://www.conf42.com/Incident_Management_2022_Kurt_Andersen_varieties_incident_response), and [Nick Mason and Emily Arnott on too many people in an incident](https://www.conf42.com/Incident_Management_2022_Nick_Mason_Emily_Arnott_too_many_people).

[Watch Hila Fish's talk](https://www.conf42.com/Incident_Management_2022_Hila_Fish_talk_the_talk__walk_the_walk)

[Watch the talk on YouTube](https://youtu.be/1womCPYaBj4).

## Watch the talk

[Incident Management - Talk the Talk, Walk the Walk](https://www.conf42.com/Incident_Management_2022_Hila_Fish_talk_the_talk__walk_the_walk) at Conf42 Incident Management 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

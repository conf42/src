# Put the fire out before you rebuild the stairs

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/cloud2024/mitigate-dont-fix-incidents

In short: Richard Finlay Tweed at Conf42 Cloud Native 2024 on incident habits from hundreds of incidents, starting with mitigate, don't fix

When something breaks, an engineer's first instinct is to open the source code and find the bug. Richard Finlay Tweed, Senior Site Reliability Engineer, spent his Conf42 Cloud Native 2024 talk arguing that this instinct is wrong, at least at the start of an incident: stop the damage, restore service, and save the fix for later. The talk is short, built on lessons from hundreds of software incidents, and every point is mapped onto a house fire.

He says up front what it is not: a guide to incident management process. It is about how people behave during incidents, and where that behaviour goes wrong.

## What counts as an incident?

His own definition: "An incident is a coordinated response to mitigate an issue." The key word is coordinated. In the burning house, declaring the incident means putting the fire out and getting everyone out safely, not choosing new wallpaper.

## Why shouldn't you fix the bug?

Because it takes too long and can make things worse. "Sorry to break it to you, but this is a complete waste of your time in these situations, especially at the start of an incident," Richard Finlay Tweed said at Conf42 Cloud Native 2024. However fast your CI and however solid your tests, building a fix and testing it to your team's standard won't beat a rollback, a feature flag or traffic shifted away. An incident is no excuse to skip safe coding practices either. And if you need another team, page them.

The analogy: you don't install a replacement wooden stairwell while the house is still on fire.

Panic belongs in the same section. Take a moment to see what is actually happening before acting, the way you'd check how far a fire has spread and what kind of extinguisher is nearby before putting water on an oil fire.

## Who is in charge?

Without clear ownership, incidents fail in one of two ways. Either the bystander effect sets in (surely someone else is on it), or everyone tries to be the hero and gets in each other's way. The fix is roles:

- An **incident manager** coordinates, keeps track of who is doing what, and does not touch the fix.
- An **operations lead** is hands-on-keyboard for the mitigation.

Ask for specific things with a specific time for updates. Hand over explicitly: "will you take over as incident manager?", then confirm it out loud. In the house fire, whoever finds the fire is incident manager until the firefighters arrive, and then briefs them: how many people are inside, how far it has spread.

Against decision paralysis he has a neat trick: don't ask "what should we do?" State what you're going to do and ask whether anyone disagrees. Engineers love correcting someone who's wrong; his slide credits the idea to Ward Cunningham. And write everything down: who thought what, what was done and why. Latecomers get up to speed faster, and the write-up becomes much easier.

## What should you learn afterwards?

More than the bug. Incidents show how your systems, your processes and your people really behave, which is often not how they behave nine to five. His examples: the silence and escalate buttons sit too close together for a 4am brain, and now a director is awake. Or the runbooks only use the service's old name, and half an hour goes to working out what it is. Expect most of your preparation to be forgotten in the heat of the moment; what matters is getting back on track.

## Should you declare an incident?

If you're wondering, yes. Wondering at all means it deserves investigation. If it turns out unnecessary, ask the five whys about that too; dashboards that are always red because of a bad threshold are a bug in their own right. A smoke alarm that goes off for burnt toast beats one that stays quiet during a real electrical fire.

He points to the Google SRE book's incident management guide and the US National Incident Management System for the process side.

## Who should watch?

New on-call engineers before their first big incident, and teams whose incidents keep turning into group debugging sessions. It is brief and non-technical, and that's the point.

## Related Conf42 talks

- Robert Ross on [the incident response process](https://www.conf42.com/Chaos_Engineering_2021_Robert_Ross_incident_response_process).
- Einat Mahat on [on-call practices that work](https://www.conf42.com/Incident_Management_2023_Einat_Mahat_oncall_heroes_effective_practices).
- Ivan Merrill on [doing science in incident response](https://www.conf42.com/Platform_Engineering_2023_Ivan_Merrill_incident_response_lets_do_science_instead).

[Watch Richard Finlay Tweed's talk](https://www.conf42.com/Cloud_Native_2024_Richard_Finlay_Tweed_repair_burning_house)

[Watch the talk on YouTube](https://youtu.be/JnGvxySjylE).

## Watch the talk

[Why repair a burning house? A guide to incident management](https://www.conf42.com/Cloud_Native_2024_Richard_Finlay_Tweed_repair_burning_house) at Conf42 Cloud Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

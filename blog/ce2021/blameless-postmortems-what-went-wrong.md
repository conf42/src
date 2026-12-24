# Write the postmortem about what went wrong, never who did

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/ce2021/blameless-postmortems-what-went-wrong

In short: Pranjal Deo (Google) at Conf42 Chaos Engineering 2021 on blameless postmortems - what goes in one, when to write it, and how leaders keep the culture alive

A postmortem that names a culprit teaches the company one thing: next time, keep quiet. Pranjal Deo, Engineering Program Manager in Google's SRE organisation and co-author of the blameless postmortem chapter in *The Site Reliability Workbook*, made that case at [Conf42 Chaos Engineering 2021](https://www.conf42.com/Chaos_Engineering_2021_Pranjal_Deo_postmortem_culture_blameless). The takeaway: psychological safety and learning from failure only look like they pull against each other. A well-written postmortem gives you both.

Deo is clear about scope at the start. This is not a lecture on SRE or on fixing outages, and not a step-by-step template tutorial. It is about why postmortems matter, why good ones are hard to write and what to do once you have a pile of them. The talk also sets out to dispel the idea that the practice is only for big companies or deep technical problems. Deo has even used the same framework for personal situations where things didn't go to plan.

## What goes into a postmortem?

The definition: a written record of an incident, its impact, the actions taken to mitigate or resolve it, the root cause and the follow-up actions that stop it recurring. The template in the talk starts with an executive summary (dates, who has access, duration, user impact, how it was detected and resolved). Next comes background for readers from elsewhere in the company, since the best practice is that anyone can read any postmortem. Then impact, root cause, trigger and recovery. Then lessons learned, split into what went well, what didn't, and the speaker's favourite section: where did we get lucky? Finally action items, each measurable, with an owner, a priority and a tracking ID, plus a glossary.

You don't write one for every failure. Teams agree the criteria before an incident happens, and those differ a lot: an e-commerce reliability team measures failure in a different way from a product team. The examples cover business triggers (users affected, revenue lost), product ones (a canary showing a regression, a risky push during a freeze) and people ones (a disruptive reorg, a project that overloaded people for months). Small, similar incidents can share one postmortem.

## Why blame breaks the whole thing

A blameless postmortem assumes everyone acted with good intentions on the information they had. "It focuses on what went wrong instead of who did wrong," Deo said at Conf42 Chaos Engineering 2021. The reason is plain human nature. Postmortems are permanent artefacts, so the person who caused an outage worries about being fired, not getting promoted, or being laughed at by future colleagues, and people with those worries hide facts. Blame is bad for the business too. The action item fire the human leaves the system that allowed the mistake in place, ready for a newer, less experienced hire to repeat it.

The worked example is a root cause line that names one engineer for not setting up alerting on a storage cluster and calls the result a disaster. It is blameful and dramatic, and those words add nothing. The rewrite sticks to facts: "the hard drives in one of the trading storage clusters run out of space, and this was not noticed due to a lack of alerting." Add the knock-on effect (trades redirected to other clusters that were nearly full too) and an action item with an owner and a tracking ID.

## What leaders can do

Write a few postmortems yourself and share them widely. That sets the tone and lets you try out the format. Once there is a collection, use it as training material, for example the Wheel of Misfortune, a role-play where a cast of employees re-enacts a past postmortem. Reward the right behaviour: highlight good postmortems in meetings, reward closing action items, and count reliability work in performance reviews. With senior management's support, you can even publicly celebrate the person who was the proximate cause of a big outage, if they escalated sensibly and honestly documented the system failures that let it happen.

## The part after the document

Action items that are never closed mean the incident comes back, probably bigger. Review postmortems and their action items on a regular schedule, look for recurring themes, and as a stretch goal build tools that aggregate postmortems across product boundaries. The talk also lists the signs a culture is fading: no time to write, the same incidents repeating, blameful language from someone senior, people avoiding the process altogether. The closing line is the one to remember: the cost of failure is education.

## Who should watch

Engineering managers starting a postmortem process, and SREs whose postmortems are written but never read. It is a culture talk with a usable template inside it, and it pairs well with the SRE Workbook chapter Deo co-authored.

## Related Conf42 talks

- Julie Gunderson on [postmortems and continuous learning](https://www.conf42.com/Chaos_Engineering_2021_Julie_Gunderson_postmortem_continuous_learning_blameless_culture) at the same event.
- Fabricio Buzeto on [Dia de los Muertos postmortems](https://www.conf42.com/Chaos_Engineering_2021_Fabricio_Buzeto_dia_de_los_muertos_postmortems) at Conf42 Chaos Engineering 2021.
- Ramon Medrano Llamas on [postmortem culture at Google](https://www.conf42.com/Site_Reliability_Engineering_2022_Ramon_Medrano_Llamas_postmortem_culture_google) at Conf42 SRE 2022.

[Watch Pranjal Deo's talk](https://www.conf42.com/Chaos_Engineering_2021_Pranjal_Deo_postmortem_culture_blameless)

[Watch the talk on YouTube](https://youtu.be/6bAqj6B4m-Q).

## Watch the talk

[Blameless Postmortem Culture](https://www.conf42.com/Chaos_Engineering_2021_Pranjal_Deo_postmortem_culture_blameless) at Conf42 Chaos Engineering 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

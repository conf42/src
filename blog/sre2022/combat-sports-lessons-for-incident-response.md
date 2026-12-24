# Restarting the server is a haymaker, and other lessons from the ring

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/sre2022/combat-sports-lessons-for-incident-response

In short: Paul Marsicovetere (Formidable) at Conf42 Site Reliability Engineering 2022 on five combat sports principles that apply to incident response

Boxing and SRE share more than bad sleep. At Conf42 Site Reliability Engineering 2022, Paul Marsicovetere, Senior Cloud Infrastructure Engineer at Formidable in Toronto, mapped five combat sports principles onto incident response, plus a bonus from Mike Tyson. It's a short, light talk, and the haymaker metaphor alone is worth keeping for your next incident review.

Before Formidable, Paul spent three years in SRE at Benevity in Calgary, and he is clearly a serious MMA and boxing fan. Thankfully, as he notes, SRE rarely involves bodily injury, depending on where you work.

## Sometimes you're the hammer, sometimes the nail

Some days you add an availability zone for redundancy, speed up slow database queries, or ship a backup and restore setup you trust. You're the hammer. Other days a cloud region goes intermittently dark or your DNS disappears, and you're the nail. You can't architect around every outage, and your next one is never far away. Paul's advice is to roll with the punches and not be too hard on yourself, because the good days come back around too.

## Don't throw and hope, aim and fire

Fighters are tempted by haymakers, the wild swing that might end the fight. The SRE haymakers are familiar: bump the CPU or memory and see, kill processes to free resources, or turn it off and on again. They can buy debugging time, and sometimes they even work. But as a default response they are not a long-term tactic. Precision beats power and timing beats speed: investigate, find the root cause or causes, then fire the fix through monitoring, alerting or a code deployment.

## Don't react, respond

Paul's joke here is that this isn't another JavaScript framework. In the ring, an uncontrolled reaction can cost the fight or expose a flaw. In an incident, it's the urge to believe everything is collapsing, or to start blaming colleagues, vendors or the code, and blame is very hard to undo. A measured response keeps the team focused and shows calm leadership. That is why it is called incident response, not incident reaction.

"So remember to take a moment to breathe, think, plan and then respond accordingly," Paul said at Conf42 Site Reliability Engineering 2022.

## It only takes one punch to change a fight

One well-placed command can end an incident: a firewall rule, upgrading or downgrading a package, moving traffic from one availability zone to another. The same is true in reverse. Paul's warning is against cowboy moves mid-incident, like updating a database row or restarting a server without telling anyone. Talk to the team, get agreement, then press Enter.

## The fight is won or lost in preparation

Fail to prepare, prepare to fail. For SRE, that means game day exercises for disaster recovery, so a real outage feels less unfamiliar and the team has already rehearsed its roles and coordination. It also means deploying to pre-production or staging before production, and automated tests in pipelines. Paul admits the trade-off with deployment velocity, but argues it builds confidence and means less winging it.

## The bonus round

Mike Tyson's line closes it: everyone has a plan until they get punched in the face. Failing tests, a wrongly sized scaling group or an expired SSL certificate can derail the best launch plan. Adapting gets easier with experience, but the random punches never stop. Protect yourself at all times.

## Who should watch

Engineers new to on-call, and team leads looking for a memorable way to talk about incident behaviour. It's a culture talk with no tooling or numbers, short enough to watch between pages.

## Related Conf42 talks

- Paul Marsicovetere on [optimizing incident response](https://www.conf42.com/Chaos_Engineering_2022_Paul_Marsicovetere_optimizing_incident_response) at Conf42 Chaos Engineering 2022.
- Robert Ross on [the incident response process](https://www.conf42.com/Chaos_Engineering_2021_Robert_Ross_incident_response_process) at Conf42 Chaos Engineering 2021.
- Mandi Walls on [game days and chaos engineering](https://www.conf42.com/Incident_Management_2022_Mandi_Walls_game_days_chaos_engineering).

[Watch Paul Marsicovetere's talk](https://www.conf42.com/Site_Reliability_Engineering_2022_Paul_Marsicovetere_combat_sports_principles_sre)

[Watch the talk on YouTube](https://youtu.be/ufTSA8r0LRY).

## Watch the talk

[Combat sports principles that apply to Site Reliability Engineering](https://www.conf42.com/Site_Reliability_Engineering_2022_Paul_Marsicovetere_combat_sports_principles_sre) at Conf42 Site Reliability Engineering 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

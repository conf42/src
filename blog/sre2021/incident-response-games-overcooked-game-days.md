# Overcooked is incident command training, and nobody wants to do the dishes

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/sre2021/incident-response-games-overcooked-game-days

In short: Austin King (OpsDrill.com) at Conf42 Site Reliability Engineering 2021 on party games, co-op games, tabletops, fire drills and game days for incident response

Soccer teams drill penalty kicks and firefighters set buildings on fire to practise walking in and out. SRE teams mostly wait for the next outage. At Conf42 Site Reliability Engineering 2021, Austin King, founder of OpsDrill.com and a former Amazonian who worked on Prime Now, lays out a ladder of games for practising incident response, from Jackbox to Amazon-scale game days, each one aimed at a specific skill.

## What has to be in place first?

Two prerequisites: an incident management framework your company agrees on (he points to PagerDuty's open-sourced response training), and everyone trained on it, so that from the CEO down people know what an incident commander is. On top of that sit the human factors of resiliency: psychological safety, blameless postmortems, a growth culture, tight feedback loops and shared ownership, so you do not depend on one hero who can never take a holiday.

Then the incident skills. Responders need curiosity and problem solving; he has watched teams accept the first hypothesis (it's probably networking) and lose 45 minutes to an hour and a half before looking elsewhere. Incident commanders need communication, delegation and coordination. And everyone needs knowledge of the specific system, captured in runbooks. Weakness here shows up as longer MTTR, the bystander effect on the call, and the blame game about who pushed on Friday at four.

## Which games train which skill?

He arranges them like Maslow's hierarchy, each level building on the one below:

- **Trust and safety: party games.** Jackbox, played over Zoom, is a team favourite; in its drawing game being bad at drawing is the point, and laughing at stick figures builds the safety to be wrong in front of each other.
- **Communication: asymmetric co-op games.** In Keep Talking and Nobody Explodes, one player sees the bomb and the others hold the defusal manual. Saying there is a yellow wire is not enough; the experts need orientation, order and colour, under a timer. It is a bridge call with a bigger penalty for ambiguity.
- **Delegation: role-based co-op games.** Overcooked starts calm, then time pressure and running out of clean plates force someone to act as chef and assign people to stations. Austin King said at Conf42 Site Reliability Engineering 2021: "And it turns out in the game, just like real life, nobody wants to do dirty dishes." Teams with an incident-commander figure get further than teams where everybody does everything.
- **Skills and knowledge: ops drills,** which is where the real systems come in.

## What are the ops drills, from cheapest to scariest?

**Tabletop exercises** need only a scenario, a call and a dungeon master, perhaps helped by the Backdoors and Breaches card deck from the security world. His example scenario: customer video uploads stop being encoded to the right codec, and the team talks through what they would check. It needs nobody's buy-in and surfaces missing metrics and stale runbooks. His best tip is the invite list: bring an executive, legal and marketing. Executives who have seen the process are less likely to storm a real incident call making demands, and more likely to prioritise operational work over features. Legal and marketing get to think through a scenario like three months of lost customer data with broken backups before it happens.

**Fire drills** page the on-call engineer to execute a specific runbook, or break a node in staging to test the alarm, the page and the failover, which often reveals that staging has no paging or monitoring wired up.

**Chaos testing** is the disciplined version, with Netflix and Gremlin as the reference points; run it as a team exercise and it doubles as a stepping stone to continuous chaos.

**Game days** are the big ones. His first was in 2008 on Amazon retail: paged at 10:30 in the morning, two months into the job, on his first on-call day, because someone had cut power to an entire building on purpose. Prime Day game days are announced and planned, simulating its odd traffic, a single hot product per hour, and the permutations of fallback feature flags.

The abstract also promises outage simulation as a research topic; the recorded talk sticks to the games and drills above.

## Who should watch

Engineering managers building on-call culture, especially for remote teams, and incident commanders looking for low-cost practice. The game recommendations are concrete enough to try at the next team social.

## Related Conf42 talks

- Quintessence Anx on [effective incident response](https://www.conf42.com/Site_Reliability_Engineering_2021_Quintessence_Anx_dont_panic_effective_incident_response) at the same event.
- Ajuna Kyaruzi on [sustainable incident management for happy SRE teams](https://www.conf42.com/Site_Reliability_Engineering_2021_Ajuna_Kyaruzi_sustainable_incident_management_happy_SRE_teams).
- Gunnar Grosch on [automated chaos engineering for resiliency](https://www.conf42.com/Site_Reliability_Engineering_2021_Gunnar_Grosch_resiliency_performance_automated_chaos_engineering).

[Watch Austin King's talk](https://www.conf42.com/Site_Reliability_Engineering_2021_Austin_King_games_improve_incident_response)

[Watch the talk on YouTube](https://youtu.be/Q1AGdtD-Ox0).

## Watch the talk

[Games We Play to Improve on Incident Response](https://www.conf42.com/Site_Reliability_Engineering_2021_Austin_King_games_improve_incident_response) at Conf42 Site Reliability Engineering 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

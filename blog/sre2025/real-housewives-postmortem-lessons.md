# What Real Housewives reunions teach about running postmortems

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/sre2025/real-housewives-postmortem-lessons

In short: Paige Cruz of Chronosphere at Conf42 SRE 2025 on seven Real Housewives lessons for postmortems: receipts, feelings, facilitation, and no blame games.

A good postmortem works like a good Real Housewives reunion: nobody gets crowned the owner of the truth, and the interesting part is why everyone remembers it differently. That is the argument Paige Cruz, Principal Developer Advocate at Chronosphere and self-declared Bravoholic, made at Conf42 Site Reliability Engineering (SRE) 2025, in one of the most fun talks of the event.

The trick is that the metaphor carries real weight. Paige starts from an off-camera argument between two cast members in the first Beverly Hills season, where each woman was sure of her own version and no tape existed. Incidents have the same shape. The on-call engineer, the manager, the bystander who only reads the report and the executive who wants a promise that it never happens again all hold partial, valid views. Even the telemetry is filtered, because someone decided earlier what was worth instrumenting.

## Receipts should be a portal, not a gotcha

Lesson one is *bring receipts*, but with a twist. On the show, receipts are saved for a dramatic reveal. In an incident write-up, Paige wants them to be a way in: instead of a dashboard screenshot, link the dashboard pinned to the incident's time range so a curious engineer two years later can rerun the query, change the window and follow the breadcrumbs. Add enough context that someone outside your team can follow along.

## Feelings are data too

Reports tend to dwell on stress and fear, which Paige frames as plain negativity bias. Her counterweights are three questions worth stealing for your template: what stopped this from getting worse, which part of the response are you proudest of, and where did we get lucky?

## The facilitator is the producer

Andy Cohen asking a cast member to finish her insult on camera is the anti-lesson: provocation for ratings, the opposite of psychological safety. Paige uses screen-time data from a fan account to show how an edit decides whose story gets told, and points out that a postmortem facilitator holds the same power. Balance airtime so seniority doesn't drown out the quiet responder, and ask *how* questions instead of *why* ones. "Why didn't you check the logs?" puts people on the defence; "how did you approach troubleshooting at that point?" gets you their context. She recommends Etsy's 2016 debriefing facilitation guide, and passes on a lovely idea from a SREcon speaker who opens every incident review with a song picked for the outage.

## The meeting before the meeting, and letting the mouse go

Where cast members self-produce through backroom texts, Paige recommends one-on-one debriefs (credited to Amy Tobey's SREcon talk) to hear from people who wouldn't speak up in a group. She ran them after a multi-hour data-loss incident her team gave an apocalyptic nickname and found layers the single group meeting would have missed. One question she highlights rarely appears in templates: did you practise self-care before and during the incident?

*Let the mouse go* is the warning against using an incident as proof that your pet reliability crusade was right all along. As she puts it, if you could predict incidents, "you would be called AIOps and at least triple your current take home pay."

The remaining lessons are time-boxing (no three-part reunion specials) and avoiding blame. Paige walks the arc from blame to blamelessness to blame-aware, and quotes Sidney Dekker's *Stop Blaming*: "People didn't make bad choices. They probably had bad choices".

## Who should watch

Anyone who runs incident reviews, writes the template, or has sat through a postmortem that felt like a trial. No Bravo knowledge needed; the clips explain themselves. If your org already does structured learning reviews, the facilitation and one-on-one sections are still worth the time.

## Related Conf42 talks

- [Julie Gunderson on postmortems, continuous learning and blameless culture](https://www.conf42.com/Chaos_Engineering_2021_Julie_Gunderson_postmortem_continuous_learning_blameless_culture) at Conf42 Chaos Engineering 2021.
- [Ramon Medrano Llamas on postmortem culture at Google](https://www.conf42.com/Site_Reliability_Engineering_2022_Ramon_Medrano_Llamas_postmortem_culture_google), the industrial-scale version of the same habits.
- [Fabricio Buzeto's Día de los Muertos take on postmortems](https://www.conf42.com/Chaos_Engineering_2021_Fabricio_Buzeto_dia_de_los_muertos_postmortems), another talk that borrows a cultural lens.

[Watch Paige Cruz's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Paige_Cruz_what_real_housewives)

[Watch the talk on YouTube](https://youtu.be/XKOSBUmY12s).

## Watch the talk

[What Real Housewives Taught Me About Postmortem Meetings](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Paige_Cruz_what_real_housewives) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

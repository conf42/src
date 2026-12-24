# Renaming your ops team to SRE is anti-pattern number one

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/sre2022/renaming-ops-to-sre-is-the-first-antipattern

In short: Niladri Choudhuri (Xellentro) at Conf42 Site Reliability Engineering 2022 on the SRE anti-patterns he keeps meeting, from renamed ops teams to tiered support

The quickest way to adopt SRE is to change the job titles on the operations team and carry on as before. Niladri Choudhuri, CEO of Xellentro, opened his Conf42 Site Reliability Engineering 2022 talk with exactly that as the first of ten anti-patterns he sees when talking to teams that say they practise SRE. The rest of the list is a tour of the ways organisations keep the vocabulary and skip the change.

It is a talk of principles and stories rather than tooling, and a fast one: each anti-pattern gets a few minutes.

## Why isn't a renamed ops team doing SRE?

Choudhuri goes back to why Google created the role: growth that traditional operations could not keep up with. SRE is about reliability *as the system scales*, whether that is new users (Zoom after lockdown started), a rising incident count, new technology or a faster stream of features. SREs automate to cut toil so people can spend their time on making the system more reliable, and they need the psychological safety to break things and learn, because a failure is the system's problem, not the person's. He also cites Google's 2020 book *Building Secure and Reliable Systems*: a system that is not secure is not reliable either.

## Should users find the outage before you do?

No, and the fix is SLOs plus alerts you can act on, on the service rather than on individual metrics. His analogy is the cockpit: hundreds of gauges, and the pilots watch four or five. Everything should be logged and traced, not everything should page. The goal is a shorter MTTR, which needs a shorter MTTD, which needs end-to-end knowledge of the system and of what normal looks like for each customer persona.

"Everything doesn't need to be alerted, everything needs to be logged, everything needs to be traced, but not alerted," Choudhuri said at Conf42 Site Reliability Engineering 2022.

## Measuring only up to your own edge

Four nines on your servers mean little if the customer reaches you over mobile data with 95% availability. He argues for SLOs set with product teams from real data, and never 100% unless you build pacemakers or aircraft. Customer experience is a journey: Spotify sells a listening experience, not a song; Uber sells a trip from booking to payment.

His best story here came from Mehdi Daoudi, founder of Catchpoint. A client saw slow responses from California on AWS; AWS sent server logs showing all was well. Only the Catchpoint end-user data convinced AWS to dig, and it took five days to find that a change had routed Californian traffic to a server in Asia instead of North America. The server metrics were green the whole time.

## Alerts: fewer, specific, and carrying evidence

Three anti-patterns cover alerting. False positives are worse than no alerts. A pager that rings all the time burns productivity, since nobody actually multitasks. And an alert that only says something is wrong wastes the responder's first minutes: it should carry the health information needed to diagnose, because a long MTTR eats the error budget that would have paid for features, security patches and chaos engineering.

## Pets, cattle and poultry

The configuration management trap gets the talk's best anecdote. Early in his career he asked for a memory upgrade from 4 MB to 8 MB; the engineer took the 4 MB chip out of the desktop of a colleague who was away at a client for a month. When the colleague came back his machine would not boot, and nobody remembered why. Multiply that by millions of components and you get the case for infrastructure as code and immutable infrastructure: pets (named servers), then cattle (VMs), then poultry (containers), replaced rather than changed.

## Incidents without tiers, fixes beyond the point

SREs belong in incident response, but not in an L1-to-L4 ladder. He wants one cross-functional team that owns the system end to end and swarms an incident, with Google's incident command roles for the big ones, and blameless postmortems shared across the organisation. He points to Monzo publishing a postmortem openly, which brought a reply from maintainers of the open-source component involved.

From there: think beyond point fixing (no release ships without a tested rollback script), stop treating the root cause as the place where you stop asking questions, and don't become a production-readiness gatekeeper that slows the flow. The final anti-pattern is treating SRE as automation alone: hiring developers to automate everything without measuring whether the automation helped. He has seen automation that made the work take longer than before.

## Who should watch

Managers and team leads starting an SRE practice, or anyone who suspects their SRE team is the old ops team with new titles. Practitioners will know most of the list, but the Catchpoint story is a good one to bring to the next SLO meeting.

## Related Conf42 talks

- Ramon Medrano Llamas on [postmortem culture at Google](https://www.conf42.com/Site_Reliability_Engineering_2022_Ramon_Medrano_Llamas_postmortem_culture_google), also at Conf42 SRE 2022.
- Ricardo Castro on [alerting on SLOs and error budget policies](https://www.conf42.com/Site_Reliability_Engineering_2022_Ricardo_Castro_alerting_slos_error_budget_policies).
- Mandi Walls on [automation and toil](https://www.conf42.com/Site_Reliability_Engineering_2021_Mandi_Walls_automation_toil) at Conf42 SRE 2021.

[Watch Niladri Choudhuri's talk](https://www.conf42.com/Site_Reliability_Engineering_2022_Niladri_Choudhuri_sre_antipatterns)

[Watch the talk on YouTube](https://youtu.be/57qGmSsLAgs).

## Watch the talk

[SRE Anti-patterns](https://www.conf42.com/Site_Reliability_Engineering_2022_Niladri_Choudhuri_sre_antipatterns) at Conf42 Site Reliability Engineering 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

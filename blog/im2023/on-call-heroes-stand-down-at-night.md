# The best on-call leaders know when to tell engineers to stand down

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/im2023/on-call-heroes-stand-down-at-night

In short: Einat Mahat (Payoneer) at Conf42 Incident Management 2023 on on-call routines, triage, lessons learned and leaders who protect engineers from burnout

Putting developers on call only works if leadership protects them from it as much as it hands it to them. At Conf42 Incident Management 2023, Einat Mahat, R&D Group Leader at Payoneer, laid out a full on-call playbook, from routine and expectations through triage and lessons learned to culture, and saved her sharpest point for the leaders: your job is to keep the pager from burning your team out.

Mahat has carried the pager since 2012 and mentored on-call engineers since 2016, and the talk is told as a superhero story, complete with an Uncle Ben quote about great power and great responsibility.

## What does a healthy on-call routine look like?

The sidekicks come first. Incident management systems such as ServiceNow and PagerDuty, dashboards, and APM tools such as Datadog and New Relic do the watching, but she ranks teammates as the most valuable sidekick: nobody should face an incident alone. Rotations are set per team, by sprint, weekly or otherwise, usually run by a team leader, and tracked in anything from a shared document to PagerDuty or Zenduty.

The expectation is simple: guard the system's health, and when summoned, by a person or an alert, respond and acknowledge. Her favourite rule of etiquette is about the human on the other end. "If it's a person calling you in the middle of the night, be nice. Trust that he's not doing that for fun," Einat Mahat said at Conf42 Incident Management 2023.

## Restore first, investigate later

Her on-call odyssey moves from proactive to reactive. The good on-call engineer watches dashboards and alerts and checks recent deployments before anything breaks; the great one scouts for trouble and fixes it before it escalates. When something does fire, the order is triage, then mitigation, with the root cause investigation held until later.

Triage starts with gathering the basic facts and getting help. If the problem is in your area, mitigate or resolve it; if not, find the right specialist and do a warm handover. Either way, you own the scene and stay until the incident is over. The primary goal is restoring service and minimising customer impact through a workaround, a rollback or a direct fix, and only then digging into why.

## What goes into a lessons-learned document?

After the dust settles, every incident gets a lessons-learned review, whether you call it a postmortem or an incident review. Her checklist: summary, detection, triage, mitigation, timeline, root cause analysis (the five whys work here), and action items with owners and ETAs. The prevention work that follows is where the value lands: runbooks and documentation for faster triage next time, tests and automations that replicate the incident scenario, and better metrics and alerts. Each incident should leave the system a little harder to break the same way.

## Leaders own the schedule, and the stand-down

The leadership list is concrete: make sure managers schedule the rotations, write the guidelines and expectations, review the process now and then so it fits the company, define incident severities and SLAs, and build an escalation policy that matches them.

The part she clearly cares about most is burnout. Respect the team's time, keep late-night calls for real emergencies, and recognise that many issues can wait until morning. "Some of my proudest leadership moment come from identifying a situation as noncritical and telling my heroes to stand down," she said. Done right, that builds trust: engineers engage more when they know they'll only be woken for something that matters.

## The culture rules

Her do's and don'ts are short. Don't play the blame game or pass incidents around like a hot potato; a blame culture stops people from taking risks or owning mistakes. Don't wait passively for solutions; show urgency. Communicate clearly with the teammates on the incident, your manager and stakeholders. Take responsibility, and do it kindly.

## Who should watch

Engineering managers setting up or repairing an on-call rotation, and engineers about to take their first shift. It's a practices talk rather than a tooling one; experienced on-call teams will recognise most of it, but the lessons-learned checklist and the leadership section are worth stealing.

## Related Conf42 talks

- Sylvain Kalache on [burnout in on-call and SRE](https://www.conf42.com/Observability_2026_Sylvain_Kalache_burnout_oncall_sre) at Conf42 Observability 2026.
- Tom Granot on [the on-call developer](https://www.conf42.com/Cloud_Native_2021_Tom_Granot_on_call_developer) at Conf42 Cloud Native 2021.
- Tanya Janca on [incident response for developers](https://www.conf42.com/Incident_Management_2023_Tanya_Janca_incident_response_developers) at the same event.

[Watch Einat Mahat's talk](https://www.conf42.com/Incident_Management_2023_Einat_Mahat_oncall_heroes_effective_practices)

[Watch the talk on YouTube](https://youtu.be/j5ELYy0GClo).

## Watch the talk

[Creating On-Call Heroes: Strategies for Effective On-Call Practices](https://www.conf42.com/Incident_Management_2023_Einat_Mahat_oncall_heroes_effective_practices) at Conf42 Incident Management 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

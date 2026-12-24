# Once a human is paged, the outage lasts at least 20 minutes

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/ce2022/minimize-incident-impact-ttd-ttr-tbf

In short: Ayelet Sachto (Google) at Conf42 Chaos Engineering 2022 on cutting incident impact by shrinking time to detect, time to repair and failure frequency

Failures will happen, so the useful question is how much they hurt. At Conf42 Chaos Engineering 2022, Ayelet Sachto, Strategic Cloud Engineer at Google (and at the time an SRE on GKE SRE in London), splits the painful window into three parts you can attack separately: time to detect, time to repair, and time between failures.

Her most quotable number comes from Google's own experience. Ayelet Sachto said at Conf42 Chaos Engineering 2022 that "once a human is involved, the outage will be at least 20 to 30 minutes", which is the case for automation and self-healing in one sentence.

## What counts as an incident?

She starts with definitions, briefly. An incident is an issue escalated because it's too big to handle alone and needs an immediate, organised response; not every page becomes one. Then the vocabulary: SLIs tell you how the service is doing right now, SLOs set a target over a window, SLAs say what you'll do (a refund, say) if you miss it, so SLOs must be stricter than SLAs. User happiness is measured per user journey, and the ones that matter most are critical user journeys.

## Time to detect: alert on what users feel

Time to detect (TTD) runs from the moment an outage starts to the moment a human is notified. Her levers:

- Align SLIs as closely as possible with what users expect, whether those users are people or other services, and review them periodically.
- Align alerts with SLOs.
- Pick the measurement strategy that fits the data: streams, logs or batch processing.
- Balance speed against noise. Alerting too fast causes alert fatigue, alerting too slowly hurts customers.

Noisy and non-actionable alerts are, she says, the complaints Google hears most often from operations, DevOps and SRE teams alike. Only page on things that need immediate action, send them only to the owners, and route the rest to the right place: a ticket, a dashboard, or a metric you pull when debugging.

## Time to repair means mitigate, not fix

Time to repair (TTR) runs from the alert to mitigation, and she stresses that word. It's not the time to land a code fix; it's the time to stop the customer impact, for example by shifting traffic to another region.

This part is mostly human. Unprepared on-callers mean longer repairs, so train them: disaster recovery testing, shadowing, Wheel of Misfortune exercises. Use a clear incident process; Google's IMAG protocol is based on the Incident Command System used by firefighters and medics, with defined roles, tasks and communication channels. Write playbooks, start simple, and let new joiners update them during onboarding (see it, fix it). Watch shift load, because exhausted responders repair slowly. And build dashboards per audience: a manager's SLO view is not a troubleshooting dashboard.

## Time between failures: ship smaller, break on purpose

Time between failures runs from the end of one outage to the start of the next. Beyond fixing what risk analysis turns up, she recommends avoiding global changes, using progressive and canary rollouts over hours, days or weeks, wiring automated testing and automatic rollback into CI/CD, building in redundancy and graceful degradation, and practising chaos engineering and automated disaster recovery tests to find issues before they find you.

## Let the postmortems choose your priorities

The last tool is the blameless postmortem: assume good intentions and fix the system that allowed the incident, not the people. Her practical tip goes further: once you have a critical mass of postmortems, mine them for patterns and let them decide where to invest. She encourages customers to keep a shared repository and share it broadly across internal teams.

## Who should watch

On-call engineers and team leads who want a structured way to argue for investment in alerting, training or rollout tooling. It's a well-organised overview rather than a deep technical talk, and it comes with a curated list of Google SRE resources.

## Related Conf42 talks

- Paul Marsicovetere on [optimizing incident response](https://www.conf42.com/Chaos_Engineering_2022_Paul_Marsicovetere_optimizing_incident_response), from the same event.
- Julie Gunderson on [postmortems, continuous learning and blameless culture](https://www.conf42.com/Chaos_Engineering_2021_Julie_Gunderson_postmortem_continuous_learning_blameless_culture) at Conf42 Chaos Engineering 2021.
- Ramon Medrano Llamas on [postmortem culture at Google](https://www.conf42.com/Site_Reliability_Engineering_2022_Ramon_Medrano_Llamas_postmortem_culture_google) at Conf42 SRE 2022.

[Watch Ayelet Sachto's talk](https://www.conf42.com/Chaos_Engineering_2022_Ayelet_Sachto_reliable_systems_minimize_incidents_impact)

[Watch the talk on YouTube](https://youtu.be/u24KSshT2js).

## Watch the talk

[Maintaining Reliable systems: How to minimize Incident's impact?](https://www.conf42.com/Chaos_Engineering_2022_Ayelet_Sachto_reliable_systems_minimize_incidents_impact) at Conf42 Chaos Engineering 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

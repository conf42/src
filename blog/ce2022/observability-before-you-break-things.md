# Chaos testing without observability is just chaos

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/ce2022/observability-before-you-break-things

In short: Narmatha Bala (Microsoft CSE) at Conf42 Chaos Engineering 2022 on golden signals, SLOs and alerts that make chaos tests readable

Breaking a system on purpose only teaches you something if you can see what broke. That's the whole argument of Narmatha Bala, Senior Software Engineering Manager at Microsoft CSE, at Conf42 Chaos Engineering 2022: before you inject a single fault, know what normal looks like, which signals will move, and who gets paged when they do.

Narmatha Bala said at Conf42 Chaos Engineering 2022 that "chaos engineering without doing observability will just lead to chaos". Her talk is a compact checklist for avoiding that, drawn from her work running the observability chapter of the CSE Engineering Playbook.

## What does "normal" look like?

Chaos experiments start from a steady state and a hypothesis, then measure the deviation. Her definition of observability fits that loop neatly: the ability to answer new questions with existing data. To describe normal she uses three groups of attributes:

- **Service health**: is the API answering 200 OK?
- **Resource health**: CPU, memory, disk I/O under stress.
- **Business transaction KPIs**: logins per second, searches per second, whatever the business actually counts.

None of these helps much on its own. They become useful when they land on a dashboard built for a specific stakeholder. An SRE running a chaos test needs a different view from everyone else, and throwing every metric onto one combined dashboard serves nobody. Alerts, in her framing, are the end result of a dashboard.

## The golden signals, with numbers attached

To decide what to measure she reaches for Google SRE's four golden signals: traffic, latency, errors and saturation. Her worked example sets a baseline of roughly 200 requests per second, 500 milliseconds per request, zero errors, CPU under 20% and memory under 50%. Then the chaos test pushes traffic to 500 or 600 requests per second, and you watch how latency drifts, whether timeouts start appearing, and which resources saturate first.

## Logs that don't talk to each other aren't observability

The most relatable part is a story from earlier in her career. The team had logs and alerts in place and felt confident, until production troubleshooting showed the logs were atomic: no correlation between components, no context, so finding the cause took far too long.

An actionable failure, as she defines it, is one where the time from spotting a problem to recovering from it is minimal. That takes logs with enough runtime context to point at the problem area, correlation of cause and effect across components, and ingestion plus analytics engines that can actually crunch the volume. Logging everything isn't the same as being able to read it.

## Use SLOs to decide when chaos is allowed

She runs through the SLA, SLO and error budget basics with a mapping provider and a ride-sharing app: the SLA promises maps available 99.99% of the time and two weeks' notice before API changes, the SLOs are what the provider's team must hit to keep that promise, and the error budget at 99.99% works out to about 52 minutes a year.

The chaos-specific twist is how SLOs shape the experiment. Before testing, they tell you which failures are critical for users (is a little buffering on a streaming service an incident, or does it fix itself?). During testing, they tell you when not to inject: if user experience is already deteriorating, adding more uncertainty is the wrong move. And with live feedback from the golden signals you can decide whether to turn the traffic up or back off.

## Treat each chaos run as an audit of your alerts

A chaos test is also a rehearsal for your alerting. While the system degrades, she suggests asking: which alarms are missing, are they measuring causes or only symptoms, are the thresholds right, and does each alert reach the team that owns the fix? A threshold set too low brings alert fatigue, and people stop reacting to pages. Better to discover that during a planned experiment than at 3am.

Her closing advice: start small with the auto-instrumentation your tooling already gives you, correlate distributed logs and traces, iterate on instrumentation as you find gaps, and celebrate the learnings when something turns out not to work.

## Who should watch

Intermediate practitioners whose chaos experiments produce more confusion than insight. It's a short, principles-level talk with no tool demos, and a good companion to anything more hands-on.

## Related Conf42 talks

- Ayelet Sachto on [minimizing incident impact](https://www.conf42.com/Chaos_Engineering_2022_Ayelet_Sachto_reliable_systems_minimize_incidents_impact), from the same event.
- Vishnu Vardhan Chikoti on [using the results of chaos experiments](https://www.conf42.com/Chaos_Engineering_2022_Vishnu_Vardhan_Chikoti_utilising_results_from_chaos_experiments) at Conf42 Chaos Engineering 2022.
- Quintessence Anx on [sensory-friendly monitoring](https://www.conf42.com/Chaos_Engineering_2021_Quintessence_Anx_monitoring_sensory_friendly) at Conf42 Chaos Engineering 2021.

[Watch Narmatha Bala's talk](https://www.conf42.com/Chaos_Engineering_2022_Narmatha_Bala_observability_confidence_observability_practices)

[Watch the talk on YouTube](https://youtu.be/KEP0VZUhQ40).

## Watch the talk

[Confidence in Chaos - How properly applied observability practices can take the ‘chaos’ out of chaos testing](https://www.conf42.com/Chaos_Engineering_2022_Narmatha_Bala_observability_confidence_observability_practices) at Conf42 Chaos Engineering 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

# Using chaos experiments to train on-call engineers, not just systems

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/sre2022/chaos-experiments-as-on-call-training

In short: Eran Levy (Cyren) at Conf42 Site Reliability Engineering 2022 on On-Call Like a King, workshops that replay real incidents with chaos experiments

Chaos engineering is usually sold as a way to harden systems. At Conf42 Site Reliability Engineering 2022, Eran Levy, Director of Engineering at Cyren, showed it working on the people instead: a workshop series called On-Call Like a King, where engineers investigate simulated production incidents in a test environment before they meet the real thing at 3am.

The takeaway is refreshingly low-tech. You don't need a chaos platform to start; Cyren began by reproducing incidents by hand.

## Why do cloud native engineers need this?

Eran's framing: engineers no longer throw artifacts over the wall to operations. They design, build, release and support their services, and those services sit in what he calls deep systems, a long chain of dependencies on top of a platform. His example scenario: you're on call, back pressure is burning your SLO, and a third of your deployment can't reschedule because of node availability in one availability zone. Knowing your programming language well doesn't help. Knowing AZs, pod affinities, pod status and how to read cluster events does.

So the workshops have two goals: practise on recent production failures, and learn cloud native practices and tooling along the way.

## How is a session run?

Cyren's on-call setup frames it: weekly engineering shifts, a NOC watching 24/7, severity one to three alerts mapped to business impact, and alert playbooks. The toolbox includes Jaeger, Kibana and Grafana.

Each workshop has three parts: an intro that restates the motivation and agenda, a slot for announcements (on-call process changes, architecture updates), then the challenge. The challenge is capped at two incident simulations and the whole session at 60 minutes, because concentration drops after that. If the team works hybrid, run it when people share a room; Eran found it much more productive.

The incidents run in a non-production environment that is close to real. The experiments are prepared in advance so they can be launched in a few clicks. Cyren recently adopted LitmusChaos, but Eran's advice is not to rush into tooling or spend time building it. Pick any chaos tool you like, or simulate the incident manually as Cyren did for the first two years.

## What makes the challenge work?

The facilitator shows a minimal incident brief, a few alerts and their Grafana dashboards, because that's all you get in a real page. Then engineers get time to dig alone: cluster metrics, logs, service status. Eran pushes them to think about customer impact, since in a severity one the on-call engineer has to communicate it and look for a workaround, and many engineers aren't used to that.

Then pause and talk. Ask one person to show their Grafana dashboard, another their Kibana query, a third how they find the trace in Jaeger. "We have found out that the discussions around the incidents is a great place for knowledge sharing," Eran said at Conf42 Site Reliability Engineering 2022. People swap CLI tools, someone spots an architectural oddity, and occasionally a suggestion lands on the tech debt list.

The facilitator has to moderate, because the conversation gets heavy and the hour flies. At the end, someone presents the end-to-end analysis, which helps juniors and new joiners who won't ask questions in a big group. Record it and share notes; Eran found people rewatch the recordings, and they become onboarding material.

## What came out of it?

The playbooks improved. Each workshop surfaces know-how that goes back into Cyren's incident playbook template, which covers how to detect the issue, assess customer impact and communicate. And on-call engineers say they feel more comfortable in their shifts and know which tools they have. The talk shares no metrics on that, and the summary slide's own advice is to measure how the sessions help.

## Who should watch

Engineering managers and SRE leads who own on-call onboarding, and teams with chaos tooling that only ever gets pointed at infrastructure. It is a process talk, light on tooling detail.

## Related Conf42 talks

- Mandi Walls on [game days and chaos engineering](https://www.conf42.com/Incident_Management_2022_Mandi_Walls_game_days_chaos_engineering) at Conf42 Incident Management 2022.
- Akram Riahi on [chaos engineering with Litmus and Jenkins](https://www.conf42.com/Chaos_Engineering_2022_Akram_Riahi_chaos_engineering_alongside_litmus_and_jenkins).
- Einat Mahat on [effective on-call practices](https://www.conf42.com/Incident_Management_2023_Einat_Mahat_oncall_heroes_effective_practices).

[Watch Eran Levy's talk](https://www.conf42.com/Site_Reliability_Engineering_2022_Eran_Levy_chaos_engineering_enhance_cloud_native_practices)

[Watch the talk on YouTube](https://youtu.be/7FvQ1N40k94).

## Watch the talk

[On Call Like a King - How do we utilize Chaos Engineering to become better cloud native engineers?](https://www.conf42.com/Site_Reliability_Engineering_2022_Eran_Levy_chaos_engineering_enhance_cloud_native_practices) at Conf42 Site Reliability Engineering 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

# Use chaos experiments to train on-call engineers, not just systems

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/im2022/chaos-experiments-as-on-call-training

In short: Eran Levy (Cyren) at Conf42 Incident Management 2022 on On-Call Like a King, workshops that replay real incidents with chaos experiments

Chaos engineering is usually sold as a way to make systems more resilient. At Conf42 Incident Management 2022, Eran Levy, Director of Engineering at Cyren, described using it to make people more resilient: a series of workshops called On-Call Like a King, where engineers work through simulated versions of recent production incidents in a real environment, with the tools they'd use on a real shift.

It's a talk about a practice and how to run it, not about a chaos tool. The workshops started as a way to give on-call engineers confidence and turned into a training ground for cloud native skills.

## Why do engineers need this now?

His argument starts with how much the job has grown. Engineers design, develop, release and support what they ship; throwing artifacts over to operations is over, and teams own the full lifecycle. In his words: "We ship products and not just code."

That ownership comes with depth. A service is one link in a chain of dependencies - the deep systems idea he borrows from Lightstep. An order service fetches from one service, then another, then produces an event for a third. "Deep systems are complex and you should know how to deal with them," Eran Levy said at Conf42 Incident Management 2022.

His example of what that looks like on call: back pressure burning your SLO, trouble in one availability zone, and a third of your deployment unable to reschedule because the cluster has no node capacity. Debugging that means knowing about regions and AZs, pod affinities, pod statuses and how to read cluster events, on top of YAML, Helm, ingress and sidecars. Frameworks hide some of it, but being blind to them can hurt you one day, or more likely one night. He also points engineers at the fallacies of distributed computing.

## How is a workshop run?

Some context first. Cyren runs weekly on-call shifts, plus a team monitoring systems 24/7, with three severity levels running from business-impact alerts down to service-owner alerts, and playbooks for the alerts. In a severity one, the priority is getting the system back to normal, and the on-call engineer leads, communicates the business impact and pulls in the service owners when specialist knowledge is needed.

Each session follows the same shape:

1. **Intro and motivation**: why we're here, what happens next. Keep it short and clear so people stay focused.
2. **Recent changes**: a chance to share architecture changes, platform improvements or process updates such as a new on-call procedure.
3. **At most two incident simulations in at most 60 minutes.** Longer sessions lose people. If the team works hybrid, do it in the same room; he found the in-person communication made a real difference.

## How close to production should it be?

As close as you can manage. They run the experiments in one of their load test environments, since nothing is identical to production anyway and they've never needed production for this. Prepare the experiment so it runs in a few clicks. And don't rush to buy a tool: they started by simulating incidents manually two years earlier and only recently moved to LitmusChaos, though Gremlin or others would do. What matters is that engineers practise instead of watching slides.

Each challenge opens with a deliberately minimal brief, the way a real incident arrives: say, back pressure from a certain UTC time, the alert, and the matching Grafana dashboard. Then engineers get time alone to investigate - cluster metrics, dashboards, logs, service status - and to think about customer impact, which he says engineers aren't always aware of, along with whether there's a workaround while the fix lands.

## The facilitator's job

The facilitator pauses, asks someone to show their progress or the tools they're using, and steers. His prompts: have one engineer walk through the Grafana dashboard to check, another share their log queries, a third show how they found the trace. Point at architectural details you want people to learn, such as an async channel, and invite them to suggest designs or raise challenges - some of which end up on the technical debt list. Keep an eye on the clock.

The side effects are where it pays off. Engineers swap the CLIs and tricks that make debugging easier, and that know-how goes back into the playbooks (he shows their playbook template). At the end of each challenge someone presents the end-to-end analysis, which helps people who won't ask questions in a big room, new joiners and juniors. Record it and share notes: people watch the recordings later, and they become onboarding material.

## Who should watch

Engineering managers who own an on-call rotation and want a repeatable training format, and teams moving onto Kubernetes whose engineers have never debugged a scheduling failure. It's process-heavy and light on code. His closing advice from the slides: start quick and dirty, and measure how the sessions help.

Related talks: [Mandi Walls on game days and chaos engineering](https://www.conf42.com/Incident_Management_2022_Mandi_Walls_game_days_chaos_engineering), [Akram Riahi on chaos engineering with Litmus and Jenkins](https://www.conf42.com/Chaos_Engineering_2022_Akram_Riahi_chaos_engineering_alongside_litmus_and_jenkins), and [Lisa Karlin Curtis on using incidents to level up your teams](https://www.conf42.com/Incident_Management_2022_Lisa_Karlin_Curtis_incidents_levelup_your_teams).

[Watch Eran Levy's talk](https://www.conf42.com/Incident_Management_2022_Eran_Levy_chaos_engineering_cloud_native)

[Watch the talk on YouTube](https://youtu.be/22YGq-lw2rg).

## Watch the talk

[On Call Like a King - How we utilize Chaos Engineering to improve incident response](https://www.conf42.com/Incident_Management_2022_Eran_Levy_chaos_engineering_cloud_native) at Conf42 Incident Management 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

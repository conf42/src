# The firewall caught the bad port only 60% of the time

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/ce2021/firewall-caught-misconfigured-port-60-percent

In short: Aaron Rinehart (Verica) and David Lavezzo (Capital One) at Conf42 Chaos Engineering 2021 on testing that security controls work before an attacker does

Security teams find out a control has failed when the incident is already running. Aaron Rinehart, CTO and co-founder of Verica, and David Lavezzo, Director of Cyber Chaos Engineering at Capital One, used their [Conf42 Chaos Engineering 2021 talk](https://www.conf42.com/Chaos_Engineering_2021_Aaron_Rinehart_David_Lavezzo_cyber_chaos_engineering) to argue for the opposite order: inject the misconfiguration yourself, on a quiet afternoon, and watch what your firewalls, logs, alerts and SOC actually do with it.

## Why do security controls fail quietly?

Rinehart's starting point is that systems have outgrown our ability to model them in our heads. Continuous delivery, cloud, service meshes and immutable infrastructure let teams ship faster, and every layer adds complexity. Over weeks and months a system drifts away from the clean diagram it started as, and we learn how it really works through surprises: an outage on the payments API, a hard-coded token, a DNS error fixed in a war room.

Security tooling, he says, is still mostly monolithic, expert-driven and tied to commercial products, so it struggles to keep up. Incidents are also a bad place to learn. Within 15 minutes an executive is on the call asking for the thing to be back up, and nobody is asking why it broke.

"I've never seen a chaos engineering experiment succeed the first time we run it," Rinehart said at Conf42 Chaos Engineering 2021. His reading: our model of the system is almost always wrong.

## What did ChaoSlingr find at UnitedHealth Group?

As chief security architect at UnitedHealth Group, Rinehart wrote ChaoSlingr, the first open-source tool to apply Netflix-style chaos engineering to security. It has three parts: a generator that picks a target, a slinger that makes the change and a tracker that reports it to Slack. The published example, PortSlinger, opens an unauthorised port on an AWS EC2 security group.

The team expected the firewall to block it every time, since misconfigured ports are a 30-year-old problem. It did so about 60% of the time, because the commercial and non-commercial environments had drifted apart. The cloud-native configuration management tool, which they were barely paying for, caught it almost every time. Both tools sent good logs and an alert fired. Then the SOC got the alert and couldn't tell which account or instance it came from. Mapping the IP back by hand could take anywhere up to 30 minutes, or two hours with SNAT in play. They added metadata to the alert and fixed it, with no incident and no customer pain.

## How do you start without making enemies?

Lavezzo's half is the practical one. Start with something you can test yourself, without borrowing other teams' time: he took critical endpoint alerts that hadn't fired in a while, wrote down the attack path he expected, the defences and the alerts, and had his first results in about 15 minutes. He used non-destructive techniques such as living-off-the-land binaries and PowerShell, because leaving a machine worse than you found it is a very bad day. Then he automated it and ran it daily.

"Always be running the attacks," Lavezzo said at Conf42 Chaos Engineering 2021. Run them at a consistent time, say 08:00 every day, and an alert that shows up at 08:15 tells you something changed in your logging pipeline. Over time you get a history of alert uptime, find rules tuned so tightly that a small variation slips past, measure time-to-alert, and train new analysts on real signals instead of slide decks.

He also covers gap hunting (does switching from PowerShell to Python produce a false negative?), counting how many layers of defence can fail before you're in trouble, and turning a one-off audit snapshot into continuous evidence. And bring the data to teams as a question, not an accusation: here's what I see, here's what I think it means, what am I missing?

## Who should watch

Security engineers and SOC leads who suspect some of their alerts are decorative, and SREs who want to bring chaos experiments into the security team. Expect war stories and a method rather than tool demos, plus jokes about metal albums and Kevin Bacon.

## Related Conf42 talks

- Kennedy Torkura on [risk-driven fault injection](https://www.conf42.com/Chaos_Engineering_2021_Kennedy_Torkura_fault_injection) at the same event.
- Yury Nino and Jhonnatan Gil Chaves on [cloud security chaos engineering](https://www.conf42.com/Chaos_Engineering_2021_Yury_Nino_Jhonnatan_Gil_Chaves_cloud_security_chaos_engineering).
- David Lavezzo returning on [security that fixes things](https://www.conf42.com/Chaos_Engineering_2024_David_Lavezzo_security_fix_things) at Conf42 Chaos Engineering 2024.

[Watch Aaron Rinehart and David Lavezzo's talk](https://www.conf42.com/Chaos_Engineering_2021_Aaron_Rinehart_David_Lavezzo_cyber_chaos_engineering)

[Watch the talk on YouTube](https://youtu.be/5-nlCxeQUF4).

## Watch the talk

[Cyber Chaos Engineering: How to Implement Security without a Blindfold](https://www.conf42.com/Chaos_Engineering_2021_Aaron_Rinehart_David_Lavezzo_cyber_chaos_engineering) at Conf42 Chaos Engineering 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

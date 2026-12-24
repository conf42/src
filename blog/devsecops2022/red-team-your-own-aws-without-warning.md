# Red team your own AWS account and tell nobody first

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/devsecops2022/red-team-your-own-aws-without-warning

In short: Josh Armitage (Contino) at Conf42 DevSecOps 2022 on a surprise red team against a consultancy's own AWS - 12 minutes to identify, 88 to contain

The blue team didn't know it was a blue team until 10:03 on a weekday morning in 2019, when a virtual machine booted in a serverless-first company's AWS account. At Conf42 DevSecOps 2022, Josh Armitage, Distinguished Technologist at Contino and author of O'Reilly's *Cloud Native Security Cookbook*, tells the story of the day he and a colleague hacked the AWS environment of the cloud consultancy he then worked for, with only the leadership team in on it, and how that one morning built a security culture that outlived his time there.

## Why attack yourself?

The goal was to shift learning left. The middle of a real incident is the most expensive moment to learn your incident response process. And for a consultancy, Armitage says, you shouldn't tell clients to adopt practices you're unwilling to try on yourself.

Everyone knew security was everyone's responsibility, and there was an incident response process; nobody knew how it held up. The company had also grown from about ten people to about 30, and his rule of thumb is that processes break at around 3x. So instead of writing new ones from their heads, they would test, then build the process around the evidence.

## How do you set it up fairly?

Some choices worth copying:

- **Everyone in one room.** This was before COVID, and the consultants were normally scattered across client sites, so they gathered everyone in the office for high-bandwidth, face-to-face communication.
- **Senior engineers lose their access.** Only junior staff could change the environment, so the seniors had to work through them, pair-programming style. Nobody got to sit back while the five most experienced people handled it.
- **Leadership leaves the building.** The three directors went with the red team to a coffee shop next door, deliberately leaving a vacuum to see who would step up.
- **Rules of engagement.** The CEO set a financial limit (no crypto mining, which in 2019 was tempting) and the explicit aim was a stretch, not demoralisation. You win or lose together.

They also picked four measures for next time: time to identify, time to contain, percentage of intrusions detected (including the cleanup afterwards), and who would take responsibility.

## What happened on the day?

At 10:03 they booted the VM, which fired a Slack alert, and sent a phishing email. Six minutes later someone noticed; a minute after that a second person joined, and the red team promptly killed both their access. Soon came the call to down tools and mob the problem, and five minutes after that someone called the CEO, step one of the incident response process. Armitage watched him look at his phone, put it down and go back to his coffee.

The first response structure was one person with about 20 people reporting into him, which collapsed under its own chatter. After a regroup they polled who still had AWS access and split leadership from communication: one person made calls while a second filtered the information coming to him. They also unmasked a colleague who had been tipped off in advance and was relaying news to the red team, and moved off Slack, which the red team could read.

Meanwhile Armitage broke out of AWS altogether. An engineer had stored his GitHub credentials in Parameter Store, encrypted with KMS, but with a key policy open to any principal in the account. His lesson: KMS (and its equivalents in GCP and Azure) is fundamental, and you need to be really good at it.

The blue team declared victory at 10:57. They were wrong. After the red team got more brazen and posted a selfie in Slack, containment came at an hour and 28 minutes. Time to identify was 12 minutes, and the blue team found about two thirds of what the red team had done.

## Why the red team stayed ahead

His explanation uses John Boyd's OODA loop: observe, orient, decide, act, and whoever loops faster wins. The blue team lacked visibility and tooling, so everything was manual, while the red team created things faster than defenders could find them. The painful part: useful tools existed, but on individual laptops from client work, never shared in common repositories.

When someone objected that the scenario wasn't realistic, he pointed out it started from a single person's compromised credentials. As Armitage said at Conf42 DevSecOps 2022, "If you're not testing it with realistic scenarios, then you don't have a process at all." Backups never fail; restores do.

## From exercise to myth

Every gap went into a backlog of Jira tickets, and picking one up between engagements became a rite of passage. The day turned into company legend: years after he left, new employees still knew who he was and what he did. It started a tradition of CTFs, game days and more red team events. His closing chess analogy: novices see pieces, masters see patterns. In a real incident, which do you want next to you?

## Who should watch

Security and platform leads planning a first game day, and anyone whose incident process only works on paper.

## Related Conf42 talks

- Mandi Walls on [game days and chaos engineering](https://www.conf42.com/Incident_Management_2022_Mandi_Walls_game_days_chaos_engineering) at Conf42 Incident Management 2022.
- Yury Niño on [security chaos engineering game days](https://www.conf42.com/Site_Reliability_Engineering_2020_Yury_Nino_security_chaos_engineering_gamedays__experiments__cybera) at Conf42 SRE 2020.
- Christopher Haller on [Atomic Red Team and threat actors](https://www.conf42.com/Incident_Management_2023_Christopher_Haller_atomic_red_team_threat_actors) at Conf42 Incident Management 2023.

[Watch Josh Armitage's talk](https://www.conf42.com/DevSecOps_2022_Josh_Armitage_red_teaming_aws_practice_preach)

[Watch the talk on YouTube](https://youtu.be/5vC3wfZtnWg).

## Watch the talk

[Red Teaming AWS: Practice What You Preach](https://www.conf42.com/DevSecOps_2022_Josh_Armitage_red_teaming_aws_practice_preach) at Conf42 DevSecOps 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

# How a $5M test environment sold chaos engineering to a cautious boss

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/ce2024/sell-chaos-engineering-with-tco

In short: Kyle Shelton (Toyota) at Conf42 Chaos Engineering 2024 on selling chaos engineering to risk-averse leaders with TCO, small pilots and hard data

Asking your leadership for permission to break production is a hard sell, so don't lead with breaking things. Kyle Shelton, Senior DevOps Engineer at Toyota, used his [Conf42 Chaos Engineering 2024 talk](https://www.conf42.com/Chaos_Engineering_2024_Kyle_Shelton_risk_averse_culture) to explain how to pitch chaos engineering to conservative, bottom-line-first leaders: talk total cost of ownership, ask for small pilots, bring the data. His case study is a $5 million request for a duplicate environment that, by his account, turned into a $20 million swing.

## Why do modern systems need this at all?

Kyle started at Verizon on the VoLTE rollout. Deployments took six weeks, four of them on site racking servers, and every data center was built to 40% capacity so a failover would only push the surviving side to 80%. Today you can get a simple MVP to customers in about 45 minutes on a public cloud. That speed comes with more abstractions, more dependencies and a shared responsibility model in which a data center you don't own can hurt you.

His summary of the practice is the classic one: define steady state, write a hypothesis, inject chaos in a controlled way, observe, evaluate. He stresses that observability comes first. If you cannot put metrics and a score on your system, chaos engineering will not get you far. He also points to principlesofchaos.org and to your cloud provider's published service events as a ready-made list of real failures to test.

## Spotting the conservative mindset

Three signs to look for. A risk-averse, bottom-line-first view, where failure is framed only as lost money. Outage fatigue: at Splunk, during a move from an overseas NOC to an in-house team, he was paged at 2 am every other night, and the older engineers were worn out. And slowness: two weeks for a change board, two more for a maintenance window, six weeks before three lines of code run. "I personally hate going slow, but slow is steady sometimes," Kyle Shelton said at Conf42 Chaos Engineering 2024. Your job is to speed it up without ignoring why it is slow.

## Selling it: speak TCO

Kyle calls sales the skill he is always trying to grow, and tells how he once got an executive to fund an office soccer team by pitching it as a fix for support, sales and SRE never talking. It worked, and he met his wife through it.

For technology, the argument is total cost of ownership. His example: a managed tool at $100,000 a year looks expensive until you count the $400,000 of engineering time spent running the open source alternative. Reliability goes into the same sentence: happy customers mean happy engineers mean happy bosses, and fragility costs revenue, talent and SLAs.

His buy-in playbook:

- Do a cost-benefit analysis and bring charts, graphs and developer surveys. An old VP of his said that without charts and graphs, it didn't happen.
- Ask for a small pilot in a sandbox, win, and build on the win.
- Show you can control the blast radius.
- Speak the listener's language: business value for executives, failure types and backout plans for a CTO.
- Iterate. New errors mean new improvements.

As he put it, "you are literally asking to break things, but you're asking to break things to make them better." Lead with the second half.

## The $5 million ask

At Splunk, Kyle worked on moving the whole fleet of about 15,000 instances from Ansible and Chef to Puppet and Terraform, onto Graviton and from D-series to I-series instances, in roughly eight and a half months. He had the biggest, most customised customer, the first to pay a million dollars, with half their stack already leaving. Failure would have cost serious revenue.

He asked the chief cloud officer for $5 million to duplicate the customer's environment for three months: replicate four petabytes of data, run the migration two or three times, break things on purpose and document everything. The early runs did hit catastrophic failures, in the practice environment. The real migration went through flawlessly. He says the move to about 80 I-series instances in place of roughly 400 D-series ones gave a tenfold margin on the investment, and he does not think the migration would have happened without those tests.

## Who should watch

Engineers who already believe in chaos engineering and keep losing the argument with management. It is a persuasion talk, light on tooling, with Chaos Monkey, Harness and its open source LitmusChaos, Gremlin and Chaos Mesh named at the end as places to start.

## Related Conf42 talks

- Gabor Gerencser on [chaos war games at Vodafone UK](https://www.conf42.com/Chaos_Engineering_2024_Gabor_Gerencser_war_games), from the same event.
- Humaira Ahmed on [the fear of failure](https://www.conf42.com/Chaos_Engineering_2021_Humaira_Ahmed_fear_failure) at Conf42 Chaos Engineering 2021.
- Amir Shaked on [building a learning culture](https://www.conf42.com/Chaos_Engineering_2021_Amir_Shaked_learning_culture) at Conf42 Chaos Engineering 2021.

[Watch the talk on YouTube](https://youtu.be/Y4REVW5Zw6Y).

## Watch the talk

[Implementing Chaos Engineering in a Risk Averse Culture](https://www.conf42.com/Chaos_Engineering_2024_Kyle_Shelton_risk_averse_culture) at Conf42 Chaos Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

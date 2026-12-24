# Your roadmap needs a roadmap for how you'll ship it

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/devsecops2022/flow-roadmap-how-you-ship-the-roadmap

In short: Steve Pereira (Visible Value Stream Consulting) at Conf42 DevSecOps 2022 on flow engineering, four team maps that end in a flow roadmap

Every organisation has a feature roadmap. Almost none has a map of how the work actually gets out the door. Steve Pereira, founder of Visible Value Stream Consulting, used his Conf42 DevSecOps 2022 talk to walk through flow engineering: four collaborative maps (outcome, value stream, dependency, capability) that narrow a team from everything-is-on-fire down to one constraint, and then into what he calls a flow roadmap.

It is a short, practical tour of a facilitation method, not a security talk, which makes it a nice palate cleanser at a DevSecOps conference. Nothing here needs a tool more advanced than a whiteboard.

## Start with one outcome, not a backlog

The opening is relatable: a giant backlog, staff cuts, reorganisations, leadership asking for more, quality slipping, everyone firefighting. The first map, the outcome map, gets every stakeholder in a value stream (design, development, quality, product, leadership) on one surface to dump pains, goals, questions, ideas and context. Then the group picks a single target. His example is releasing twice as often.

Around that target the team writes down why it matters (to customers, to the team, to the business), what obstacles stand in the way, and which investigations could test a way past them. He notes you can run this map on its own when a team just needs to clear the air.

## Measure the gaps, not just the steps

The value stream map lays out every activity in one workflow, say a release or a single story's path through a sprint, and measures two things: how long each step takes, and how long the work waits between steps. Those two numbers alone usually point at one hotspot.

His tip for teams that can't agree on what a value stream is: pick one customer outcome, internal or external, and work backwards from it. Whatever makes that outcome happen is your stream.

## The hotspot is usually someone else's queue

In his example the hotspot is environment setup, and the dependency map shows why: the team waits on the data team for refreshed and cloned data, and on the DevOps team for everything else, both of whom are busy. "Often I find the biggest delays are connected to external dependencies," as he put it in the wrap-up.

The capability map then asks, per dependency: who owns the relationship, is there a backup when that person is on holiday, what skill does the team have, and what support (APIs, documentation, tooling) is missing. Those factors roll up into a score, and a simple two-factor matrix sorts the work into now, next and later. Sometimes the answer is not to take the work over but to change something on your side that makes the other team's job easier.

## Collective flow comes first

The flow roadmap holds milestones, measures of progress and an owner for each action, sharp in the short term and deliberately vague further out. "This is the roadmap for how you're going to ship all those features," Steve Pereira said at Conf42 DevSecOps 2022.

His argument for why it matters is about people as much as throughput. Collective flow means minimising delays and waste across the stream; personal flow means engagement, the sweet spot between challenge and skill. "But personal flow, I believe, starts with collective flow." An engineer who is constantly interrupted by a broken workflow can't find flow, however good their headphones are. When the workflow is fixed, he says, cycle times, lead times and fix times go down and deployment frequency goes up, though the talk gives no figures.

He also points to the Thoughtworks Technology Radar adding path to production mapping as a sign the industry is catching up with end-to-end flow thinking. And because the method was developed during the pandemic, it works remotely across time zones as well as in a room.

## Who should watch

Engineering managers, team leads and platform teams who suspect their real bottleneck is a handoff, not the code. If you have run value stream mapping before, the dependency and capability maps are the new part.

## Related Conf42 talks

- Yishai Beeri on [cycle time as a metric](https://www.conf42.com/Site_Reliability_Engineering_2021_Yishai_Beeri_Metric_Cycle_Time) at Conf42 SRE 2021.
- Stefania Chaplin on [people, processes and technologies](https://www.conf42.com/DevSecOps_2022_Stefania_Chaplin_people_processes_technologies) at the same event.
- Edidiong Asikpo on [closing the developer experience gap](https://www.conf42.com/Kube_Native_2023_Edidiong_Asikpo_closing_developer_experience_gap).

[Watch Steve Pereira's talk](https://www.conf42.com/DevSecOps_2022_Steve_Pereira_flow_engineering_boost_velocity_quality_happiness_value_stream)

[Watch the talk on YouTube](https://youtu.be/scvyet_EC8o).

## Watch the talk

[Flow Engineering - Boost velocity, quality and happiness through your entire value stream](https://www.conf42.com/DevSecOps_2022_Steve_Pereira_flow_engineering_boost_velocity_quality_happiness_value_stream) at Conf42 DevSecOps 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

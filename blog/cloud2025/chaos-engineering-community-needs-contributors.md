# Chaos engineering won adoption, and its open source projects need help

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/cloud2025/chaos-engineering-community-needs-contributors

In short: Prithvi Raj of Mirantis, ex-LitmusChaos community manager, at Conf42 Cloud Native 2025 on how the chaos community grew and why its projects need contributors.

Chaos engineering crossed the chasm, and then its open source projects started running short of people. At Conf42 Cloud Native 2025, [Prithvi Raj](https://www.conf42.com/Cloud_Native_2025_Prithvi_Raj_community_tales_future), Community Manager and Developer Advocate at Mirantis and the long-time community manager of LitmusChaos, told the story of how that community was built and gave a frank assessment of where it stands.

This is a culture talk, not a tooling tutorial. No experiments get run, but plenty of history and community-building tactics get shared.

## From Chaos Monkey to the enterprise era

Raj sketches the timeline in eras. The innovation era: Netflix's Chaos Monkey terminating instances, the Simian Army, Pumba for Docker. The early adoption era, which he lived through: former Netflix engineers founding Gremlin, and a wave of open source projects including Chaos Mesh, Litmus, Chaos Toolkit and ChaosBlade, followed by cloud offerings like AWS FIS and Azure Chaos Studio. And now what he calls the enterprise era, with Steadybit, Reliably, Harness and AWS Resilience Hub consolidating chaos as a practice large companies expect.

Along the way the practice changed shape. It's no longer one SRE terminating an instance in production. Several teams (SRE, platform, developers, QA) run their own experiments, so collaboration features, ready-made experiment libraries, CI/CD and staging runs, blast-radius control and metrics matter. He agrees with the growing habit of calling the whole loop of inject, observe, alert and manage the incident resilience engineering.

He gives Gremlin a lot of credit, a 9,000-plus member Slack, ChaosConf, years of evangelism, and says it plainly: without Gremlin you can't talk about chaos engineering.

## How the Litmus community was built

The middle of the talk is the LitmusChaos story, from a side project at MayaData through ChaosNative and Harness to a CNCF incubating project with almost 5,000 GitHub stars, and, per Scarf analytics, 500-plus enterprises running it in some form. The tactics are transferable to any open source project:

- **Slack as the front door**, with response and close times on threads tracked, because a newcomer to chaos needs answers fast.
- **Community meetings on the third Wednesday of the month**, plus an APAC-friendly slot once adoption grew in China, India, Singapore and Australia.
- **Three kinds of calls** once contributors arrived: community meetings for user stories and roadmap, contributor meetings for PRs and issues, maintainer calls for internal blockers.
- **Content as the engine**: tutorials, blogs, talks, meetups in Bangalore, KubeCon appearances, and mentorship through Hacktoberfest, GSoC and LFX. He names mentees who went on to lead.

He also thanks Conf42 for its chaos engineering events over the years, which we'll accept graciously.

## The uncomfortable part: who is going to maintain this?

The last section is the reason to watch. Raj shows Chaos Mesh with barely 100 commits in twelve months, mostly from one or two people, and says the same pattern of fading contributions affects Litmus, ChaosBlade and the rest. His list of causes: tight budgets, skepticism about breaking things in production, limited knowledge outside the SRE persona, fewer chaos talks at conferences, and a GenAI story for chaos that hasn't been told well. He sees AI as useful here, for recommending which experiments to run and when, and tying chaos to monitoring and incident management.

His ask is direct. End users who depend on these projects should give back: code, a couple of engineers' time, case studies, or just talking about it.

## Who should watch

Chaos engineering practitioners deciding which open source tools to bet on, and anyone running an open source community who wants a field-tested playbook. If you want to learn how to write your first experiment, look elsewhere.

## Related Conf42 talks

- [Chaos Engineering alongside Litmus and Jenkins](https://www.conf42.com/Chaos_Engineering_2022_Akram_Riahi_chaos_engineering_alongside_litmus_and_jenkins) by Akram Riahi, a Litmus community leader Raj mentions, at Conf42 Chaos Engineering 2022.
- [N tips for growing a healthy and active community around your open source project](https://www.conf42.com/DevOps_2023_Trista_Pan_n_tips_growing_healthy_community_open_source_project) by Trista Pan at Conf42 DevOps 2023.
- [When Gremlins Play with Cockroaches: A Chaos Experiment](https://www.conf42.com/Chaos_Engineering_2022_Rain_Leander_when_gremlins_play_with_cockroaches_a_chaos_experiment) by Rain Leander at Conf42 Chaos Engineering 2022.

[Watch Prithvi Raj's talk](https://www.conf42.com/Cloud_Native_2025_Prithvi_Raj_community_tales_future) or the [YouTube recording](https://youtu.be/jPtEHaA_Ze4).

## Watch the talk

[Chaos Engineering Community Tales and Future](https://www.conf42.com/Cloud_Native_2025_Prithvi_Raj_community_tales_future) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

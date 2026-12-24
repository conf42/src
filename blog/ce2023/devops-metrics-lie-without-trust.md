# Your DORA metrics lie unless the team trusts each other

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/ce2023/devops-metrics-lie-without-trust

In short: Tomasz Manugiewicz (Grand Parade / William Hill) at Conf42 Chaos Engineering 2023 on trust, not tooling, as the real lever of a DevOps transformation

Any team can hit a great deployment frequency: split the user stories small enough and the chart goes up and to the right. Tomasz Manugiewicz, General Manager at Grand Parade / William Hill, used his Conf42 Chaos Engineering 2023 talk to argue that a DevOps transformation runs on trust between people, and that without it even your metrics turn into theatre.

This is a culture talk, not a tooling one. No YAML, no pipelines, and a former Java developer explaining why "works for me" was never a deployment strategy.

## Why is trust the bottleneck?

Manugiewicz starts from the VUCA world (volatile, uncertain, complex, ambiguous) and offers his own engineering version, MUCA: market dynamics, unknown requirements, complex problems and ambiguous estimations. Then he reads the Agile Manifesto line by line and finds trust in every one. Individuals and interactions need people who trust each other; customer collaboration needs a customer you are not fighting over every feature; working software needs investors who trust you with their money.

The silos are where it breaks. He remembers a competition, about 15 years ago, between developers and QA: developers shipped a jar and declared it bug-free, QA sent back a pile of Jira tickets. The same blame game repeats between the people who deploy and the people who run production. DevOps, as he puts it, is just development plus operations: a shared goal, shared responsibility and shared ways of working. The tool chain is the easy part.

## What is trust made of?

His model has two pillars. The cognitive one is competence: skills, knowledge, experience and the results you show. The emotional one is character: intentions, openness and honesty, together adding up to integrity. Trust is competence plus character. Engineers tend to over-invest in the first and forget that the product owner in a planning meeting may be worried, or excited, about a feature the team considers a nightmare.

He applies it to the three things a transformation changes: team structure (he points to the book *Team Topologies*), process adjustments that will meet resistance from people who like the old way, and the tools review engineers love. Each needs trust in a different direction. The payoff is autonomy, the stage in the DevOps evolution model where individuals can work without manual approval from outside the team - the green button in Jira someone has to click before every release.

## Where does it get built?

Quoting Brené Brown, he says trust is not built in big sweeping moments but in tiny everyday ones. His two examples are the most practical part of the talk. Pair programming carries a fear of being assessed, for the senior as much as the junior, and behind it a fear of rejection. Code review raises the question every author has felt: are they reviewing my code or me? "If we will be brave enough to show ourselves, then it helps building trust," Manugiewicz said at Conf42 Chaos Engineering 2023.

That leads to vulnerability. In engineering, a vulnerability is a flaw to be found and fixed. In people, it means showing a weakness and not rushing to patch it. Retrospectives only work when people do that.

## How do metrics get gamed?

The closing argument lands hardest for anyone with a DORA dashboard. Deployment frequency and lead time for changes can be inflated by slicing work into tiny chunks. Mean time to recover can be shaved by deploying a fix behind a feature flag the client cannot see yet and stopping the clock there, before the final tests. "Give me your metrics and I will tell you whatever you want to hear," as he puts it. Honest numbers need a team that trusts each other enough to show the bad ones.

## Who should watch

Engineering managers starting a DevOps transformation, team leads whose metrics look suspiciously good, and engineers who have been on either side of a dev-versus-QA standoff. If you want an implementation guide, look elsewhere; this is about the people the implementation depends on.

## Related Conf42 talks

- Christopher Harrison on [changing culture, not just tools](https://www.conf42.com/DevOps_2023_Christopher_Harrison_change_culture__not_just_tools) at Conf42 DevOps 2023.
- Mandi Walls on [the culture challenges of DevOps](https://www.conf42.com/DevOps_2025_Mandi_Walls_culture_challenges_devops) at Conf42 DevOps 2025.
- Julie Gunderson on [blameless postmortems and continuous learning](https://www.conf42.com/Chaos_Engineering_2021_Julie_Gunderson_postmortem_continuous_learning_blameless_culture) at Conf42 Chaos Engineering 2021.

[Watch Tomasz Manugiewicz's talk](https://www.conf42.com/Chaos_Engineering_2023_Tomasz_Manugiewicz_trust_driven_development_devops_transformation_practice)

[Watch the talk on YouTube](https://youtu.be/gRbhNHO0jRk).

## Watch the talk

[Trust Driven Development - DevOps transformation in practice](https://www.conf42.com/Chaos_Engineering_2023_Tomasz_Manugiewicz_trust_driven_development_devops_transformation_practice) at Conf42 Chaos Engineering 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

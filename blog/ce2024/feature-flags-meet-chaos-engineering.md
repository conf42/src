# Don't roll back the release, turn the flag off

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/ce2024/feature-flags-meet-chaos-engineering

In short: Matthew Schillerstrom (Harness / LitmusChaos / OpenFeature) at Conf42 Chaos Engineering 2024 on pairing chaos engineering with feature flags

With plain continuous delivery, one bad feature in a release of fifteen means rolling back all fifteen. At Conf42 Chaos Engineering 2024, Matthew Schillerstrom (Harness / LitmusChaos / OpenFeature), a product manager for feature flags at Harness who previously ran chaos engineering product work at Gremlin and built the chaos engineering programme at Target, argues that two practices fix complementary halves of the problem: chaos engineering tells you how the system fails, and feature flags let you stop a failing change without redeploying.

He also worked at a nuclear power plant on keeping things safe and reliable, which explains the tone: calm, and very interested in knowing how things work before they break.

## What happens when a release turns into an incident?

He describes an exercise with his team that needed no chaos tooling at all, just a Miro board. Draw the happy path: developers ship, customers use and give feedback, the business tests new ideas. Then add the incident column (network outage, disk failure, whatever) and fill in everything the team must do before it gets back on the happy path: the page or the customer report, dashboards, responding, fixing, testing, troubleshooting. Support, ops, several development teams, security and database people all pile in. The feature that was meant to make customers happy has become an incident, and teams get so used to it that they normalise it.

## Why is CI/CD not enough?

Because it ends at the production deployment. His slide lists the problems: one bad feature means a full rollback, deploy and release are the same event, you cannot control who gets a feature, production issues hit every user, and you cannot isolate a change. The result is reduced velocity, increased risk and a poor developer experience, with developers babysitting deployments because releasing to prod also means releasing to every customer.

The business side gets numbers. Cloud infrastructure spending rose 23% in 2023, his slide says, citing Canalys, and Gartner forecasts public cloud end-user spending of $678.8 billion in 2024, up 20.4%, with generative AI services adding pressure. Incidents drive part of that cost, as teams over-provision to recover. He also counts churn, onboarding, training, risk and, interestingly, being too reliable: you do not need five nines, just enough for the customer experience you are after.

## What questions does chaos engineering answer?

Kubernetes is meant to self-heal, yet the common failure modes remain (system instability, resource exhaustion, resource contention, configuration errors, scaling issues), and the applications on top may not survive them. Resiliency patterns in code and infrastructure exist to degrade gracefully, but he sees a lack of testing, and people still laugh when chaos engineering comes up. His comparison is child car seats: what seemed fine decades ago looks absurd now, and in a few years skipping proactive testing may look the same.

The questions he puts to teams: what are my single points of failure, where does my system tip over, what happens when a Kubernetes pod restarts, does it scale at peak, are my dashboards configured correctly, does my paging work? Without chaos experiments, you will not know.

## What does the combined workflow look like?

His four-step release workflow:

1. **Developers write code, with every change behind a feature flag.** Code ships on time and features can be tested for impact.
2. **DevOps releases to production and tests there, with nothing changed for users.** Deploys stay on time, the process stays the same, and failure can be tested safely.
3. **Product managers decide who gets the feature.** Release variations are controlled, and "you don't roll back, you just turn the flag off," Matthew Schillerstrom said at Conf42 Chaos Engineering 2024.
4. **Product and development decide what to iterate on**, faster and more collaboratively with flags.

The open source pieces he points to are both CNCF projects: LitmusChaos for chaos experiments and OpenFeature for vendor-neutral feature flagging.

## Who should watch?

Teams who ship big, coupled releases and dread rollbacks, product managers curious about controlled releases, and chaos practitioners looking for a way to make experiments part of everyday delivery. It is a conceptual talk with no demo.

## Related Conf42 talks

- Travis Gosselin on [unleashing deploy velocity with feature flags](https://www.conf42.com/Site_Reliability_Engineering_2022_Travis_Gosselin_unleashing_deploy_velocity_feature_flags) at Conf42 SRE 2022.
- Ran Isenberg on [smart AWS feature flags in CI/CD](https://www.conf42.com/DevSecOps_2022_Ran_Isenberg_level_up_cicd_smart_aws_feature_flags) at Conf42 DevSecOps 2022.
- Saranya Jena and Sarthak Jain (Harness) on [a chaos step in CD pipelines](https://www.conf42.com/Chaos_Engineering_2024_Saranya_Jena_Sarthak_Jain_embracing_resilience_power_cd_pipelines), at the same event.

[Watch Matthew Schillerstrom's talk](https://www.conf42.com/Chaos_Engineering_2024_Matthew_Schillerstrom_feature_flags_reliability_agile_response)

[Watch the talk on YouTube](https://youtu.be/kZh1gIM_6Sc).

## Watch the talk

[Revolutionizing Software Development: Integrating Chaos Engineering and Feature Flags for Enhanced Reliability and Agile Response](https://www.conf42.com/Chaos_Engineering_2024_Matthew_Schillerstrom_feature_flags_reliability_agile_response) at Conf42 Chaos Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

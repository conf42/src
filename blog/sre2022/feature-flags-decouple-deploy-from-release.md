# Deploy is not release, and feature flags are how you prove it

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/sre2022/feature-flags-decouple-deploy-from-release

In short: Travis Gosselin (SPS Commerce) at Conf42 Site Reliability Engineering 2022 on feature flags that unblock pipelines, and the costs nobody demos

Fully automated CI/CD pipelines still stall at the last step, because someone has to decide when a feature is allowed out. At Conf42 Site Reliability Engineering 2022, Travis Gosselin, Principal Software Engineer at SPS Commerce, showed how feature flags remove that gate by separating deploy from release, and then spent a good part of the talk on what the simple if/else demos leave out.

SPS Commerce runs a retail network of over 4,200 retailers, and Travis reports about 1,000 changes to production a month with a change failure rate around 2 to 2.1%.

## What is the gate that blocks the pipeline?

Travis draws the familiar picture: main is always deployable, short-lived feature branches come back through pull requests, semantic versioning tags a build, and it auto-deploys to dev. Then it stops. The gate might be a product owner who wants the feature out next Tuesday, a coordinated release with a UI that isn't ready, or a bug found in dev. Meanwhile the next feature branch lives longer than it should, other services wait on contracts, and when a critical bug fix arrives the pipeline is blocked. You end up cherry-picking from tags and hoping.

The fix is to wrap the new code path in a flag that defaults to off, so you can merge and deploy straight to production without releasing anything. In a mature setup the flag moves to a feature decision provider, a small service you ask whether feature one is enabled, in which environment, for whom. The gate now sits beside the pipeline instead of across it.

## What do flags actually buy you?

Using Martin Fowler's four types (release, operational, experiment, permission), the list is long: shorter branches, true CI, rollback by toggle instead of redeploy, A/B tests and canaries, testing in production for one user. SPS Commerce went from five environments to two by targeting features contextually.

There's a culture shift too. Travis leans on progressive delivery, with release progressions and progressive delegation: hand the switch to whoever owns the feature, often the product owner, so the engineer isn't waiting to be asked. He links it to the State of DevOps metrics (deployment frequency, lead time, time to restore, change failure rate) and notes the counterintuitive result his own numbers bear out: deploy more often and you fail less.

## The honeymoon is over

His simple example: a SetupUser method that sends a welcome email through SendGrid if a flag is on and local SMTP if it's off. A global flag lets you ship, but to test the SendGrid API key in production you'd have to turn it on for everyone. Pass the user context into the check and you can enable it for Travis alone.

Then the costs. Complexity shifts left into the code. Reasoning about the system is no longer binary; you need observability that says whether a feature was on for that user, in that environment, at that time. Flags need lifecycle management and removal. And a flag is still a code change: "I have broken production with a feature flag. Absolutely," Travis said at Conf42 Site Reliability Engineering 2022.

On build versus buy, he avoids undifferentiated engineering. Options run from key-value stores (AWS Parameter Store, Azure App Configuration, Consul, etcd) to open source providers such as Unleash to full services; SPS Commerce uses LaunchDarkly. He also cites the Thoughtworks Tech Radar's advice to start with the simplest possible toggles.

## Flags beyond the if statement

The second half is a tour of patterns. UI routing with LaunchDarkly's React router component, where a single-page app open for weeks needs a live websocket or long-polling connection to pick up flag changes. API flags for preview endpoints, shifting v1 users to v2, or quietly fixing a 200 that should have been a 204 while watching error rates. A strangler migration from a monolith to a new scheduling API using a write-to-both flag and a read flag, which surfaced production load problems they could only have found in production. Kill switches, log verbosity, sunsetting features, timed holiday releases.

The architecture warning is about user context. If one app identifies Travis by user ID and another by first and last name, targeting is inconsistent and you may pay a provider for two users. SPS Commerce only targets individual users when they're internal; external customers are enabled per organisation.

## Who should watch

Teams with CI/CD that still batch releases, and anyone about to roll flags out beyond one team. It's practical, honest about the costs, and light on vendor pitch.

## Related Conf42 talks

- Matthew Schillerstrom on [feature flags for reliability](https://www.conf42.com/Chaos_Engineering_2024_Matthew_Schillerstrom_feature_flags_reliability_agile_response) at Conf42 Chaos Engineering 2024.
- Prabesh Thapa on [feature flags with Terraform](https://www.conf42.com/DevOps_2023_Prabesh_Thapa_feature_flags_terraform).
- Ryan Vila on [feature flags for migrations](https://www.conf42.com/Cloud_Native_2026_Ryan_Vila_feature_flags_migration).

[Watch Travis Gosselin's talk](https://www.conf42.com/Site_Reliability_Engineering_2022_Travis_Gosselin_unleashing_deploy_velocity_feature_flags)

[Watch the talk on YouTube](https://youtu.be/44pJTqKfwv4).

## Watch the talk

[Unleashing Deploy Velocity with Feature Flags](https://www.conf42.com/Site_Reliability_Engineering_2022_Travis_Gosselin_unleashing_deploy_velocity_feature_flags) at Conf42 Site Reliability Engineering 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

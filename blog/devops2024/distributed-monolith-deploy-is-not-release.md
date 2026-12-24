# Your microservices ship like a monolith until deploy stops meaning release

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/devops2024/distributed-monolith-deploy-is-not-release

In short: Naresh Waswani (Simpplr) at Conf42 DevOps 2024 on escaping the distributed monolith by deploying one service at a time behind feature flags

Naresh Waswani, Senior Architect at Simpplr, describes at Conf42 DevOps 2024 a team that thought it was doing microservices and was actually running a distributed monolith: many services shipped together on release day, by checklist, with everyone on a bridge call. The fix he lays out is one idea with a lot of governance attached: a deployment of a service into production is not the same as a feature release, so put every feature behind a flag and deploy each service the moment its work is done.

The abstract pitches this for beginners to intermediates, and that is accurate. If you already run trunk-based development with flags, the challenges section is the part to watch.

## How do you know you built a distributed monolith?

The tell is the deployment pattern. Each service has its own artifact in the repository, but shipping one feature means deploying several services to production together. Waswani lists the technical causes: service boundaries drawn wrong (or a domain split so finely that one requirement touches many services), a shared data store where one schema change cascades everywhere, and too many shared libraries, so a single library change forces every consumer to redeploy.

Then there is the cause that is not technical at all: a predefined release cadence, common in SaaS. Features finished in week one wait for the monthly train. The reasons can be legitimate: marketing wants a launch with some buzz, customers cannot absorb features faster, compliance means a penetration test report goes out with each release, support needs training and user guides.

## What does release day cost?

Three things. High risk, because when a bundle of changes fails you do not know which one broke it. Long deployments, which hurt the near-zero-downtime promise of microservices. And burnout. He describes the ritual: one person per service on a bridge, deploying A, then B, then C, in a fixed order, handing over to the automation team for sanity checks, and then praying to the release god. If it fails, you often roll back everything. The team's productivity that day, he says, goes to literally zero.

## Deployment is not a feature release

The solution sounds almost too simple: deploy the service as soon as a feature is developed. Two objections follow immediately: what about the release cadence, and what about the half-finished feature Y sitting in the same branch as finished feature X?

"A deployment of a service into production is not equal to a feature release," Naresh Waswani said at Conf42 DevOps 2024. Both objections are answered by feature toggles, which at heart are the humble if condition we all already trust. Every feature goes behind a flag, off by default. With trunk-based development, half-built code can reach production safely because nobody can reach it, and turning a feature on does not need a redeploy.

The benefits he lists: low risk, since a failure points at one service you can flag off or roll back alone; flexibility to ship early when a customer is about to churn rather than waiting for the cadence; dark and beta launches to one or two friendly customers who become your live testers before wider rollout; testing in production behind a flag for a test user, when a lower environment lacks the licences or integrations; and, because you deploy daily, mastering the art of deployment.

## What does it cost you?

He is clear that nothing comes for free:

- **Low fault tolerance**: the flag service, homegrown or third party, is now on every request path. If it goes down, your entire product goes for a toss.
- **Testing explodes**: hundreds of on/off flags make full combinations impossible, so pick core use cases and services and test those combinations; add more if you have the CPU and time.
- **Governance**: naming that shows which service owns a flag, a cap on how many you keep, and a declared lifetime (two weeks, two months) enforced by fitness functions that flag expired toggles.
- **Operational ownership**: in production, product owners should own flags, because they know which customer gets what and when; in lower environments, leads, architects or QA.
- **Tech debt and learning curve**: every flag must eventually be removed, so use patterns that make flags easy to remove, not just easy to add.
- **Observability and resiliency from day zero**: you want to spot a flag flipped by mistake before a customer tells you.

## Who should watch

Teams that have split a monolith and are still deploying on a monthly train with a bridge call, and architects who need a structured argument for trunk-based development and flags. Pair it with Travis Gosselin's earlier feature flag talk for the velocity side.

## Related Conf42 talks

- Travis Gosselin on [unleashing deploy velocity with feature flags](https://www.conf42.com/Site_Reliability_Engineering_2022_Travis_Gosselin_unleashing_deploy_velocity_feature_flags).
- Matthew Schillerstrom on [feature flags for reliability and agile response](https://www.conf42.com/Chaos_Engineering_2024_Matthew_Schillerstrom_feature_flags_reliability_agile_response).
- Ran Isenberg on [smarter CI/CD with AWS feature flags](https://www.conf42.com/DevSecOps_2022_Ran_Isenberg_level_up_cicd_smart_aws_feature_flags).

[Watch Naresh Waswani's talk](https://www.conf42.com/DevOps_2024_Naresh_Waswani_continuous_delivery_stability)

[Watch the talk on YouTube](https://youtu.be/TE6edaqG3Gk).

## Watch the talk

[Efficiency in Motion: Mastering Continuous Delivery without Compromising Stability](https://www.conf42.com/DevOps_2024_Naresh_Waswani_continuous_delivery_stability) at Conf42 DevOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

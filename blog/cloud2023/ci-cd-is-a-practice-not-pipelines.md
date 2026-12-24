# You have pipelines. That doesn't mean you do CI/CD

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/cloud2023/ci-cd-is-a-practice-not-pipelines

In short: Ricardo Castro (FanDuel/Blip.pt) at Conf42 Cloud Native 2023 on why build/deploy automation isn't CI/CD, and how trunk-based work and fluid PRs get you there

Ask a room who practises CI/CD and every hand goes up, because every team has a Jenkins somewhere. At Conf42 Cloud Native 2023, Ricardo Castro, Principal Engineer, SRE at FanDuel/Blip.pt, argued that most of those hands belong to teams with build and deploy automation, not continuous integration, and that the thing standing in the way is usually the pull request workflow, not the tooling.

The talk mentions no tool, no pipeline and no YAML on purpose, and that is the point.

## What counts as CI, by the book?

Castro starts with definitions, leaning on Dave Farley: continuous integration is about keeping a clear picture of how your changes work alongside everyone else's as they progress, and continuous delivery is the ability to get changes of all types (features, configuration, bug fixes, experiments) into users' hands safely, quickly and sustainably. Continuous deployment, where it is distinguished at all, is the fully automatic last step.

Then the rule of thumb that does the damage: integrate code from every developer on the team at least daily, and get it in front of users at least daily. He adds the speed targets he cites: Farley's CI under 5 minutes, Charity Majors' whole CI/CD loop under 15 minutes, and the DORA report's elite performers going from code to production in under an hour.

## Why feature branches and PRs fight CI

The typical workflow is a main branch, a feature branch for an entire feature, a pull request, a code review, a merge. Castro walks through the cost. You open a PR and wait for someone to pick it up, 10 minutes, an hour or a week. Then come the back-and-forth rounds. Now multiply by a team of five or six people, each supposed to integrate several times a day, each interrupting the others for reviews. How many reviews can anyone actually do in a day?

The usual escape is batching changes, which means you are no longer doing CI. And the review itself is asynchronous with no two-way conversation.

## What are the alternatives?

**Trunk-based development.** Commit to main, or use short-lived branches merged straight back. He cites the State of DevOps data: trunk-based development predicts higher throughput and better stability, plus higher job satisfaction and lower burnout.

**Pair programming** to keep the review without the queue. He takes on the standard objections. Wasteful? He points to John Nosek's "The case for collaborative programming". Uncomfortable? Most people who try it find otherwise, though that one is personal preference. Bad for focus? He cites a comparison of solo and pair programming in the Journal of Educational Computing Research showing pairs sustain better focus. Time zones in remote teams are the objection he grants.

**Fluid pull requests**, the middle ground he credits to a colleague and has used for years: policies set up before development say which changes are low risk and can be merged automatically (documentation, say), which are critical and need a review, and who the right reviewer is. You trust developers to merge before review, and you track the PRs that still need a look after the merge.

## So where do the tools fit?

Borrowing Simon Sinek's golden circle: the why of CI/CD is building better software, the how is faster feedback, and build servers and pipelines are the what. They help with speed and effort, but they aren't the practice. "CI CD is not about a tool, it's about a practice," Ricardo Castro said at Conf42 Cloud Native 2023.

Why do teams stop at automation? Because automation alone is already valuable, because people lack trust in each other and reach for rules, and because the rest takes investment.

## Who should watch

Team leads whose "CI/CD" consists of a pipeline and a PR queue that takes a day to clear, and anyone about to argue for trunk-based development who wants the citations. His reading list: the Continuous Delivery and Continuous Integration books and Accelerate.

## Related Conf42 talks

- Romano Roth on [architecting for continuous delivery](https://www.conf42.com/DevSecOps_2023_Romano_Roth_architect_continuous_delivery) at Conf42 DevSecOps 2023.
- Naresh Waswani on [continuous delivery and stability](https://www.conf42.com/DevOps_2024_Naresh_Waswani_continuous_delivery_stability).
- Zan Markan on [the need for speed in CI/CD setup](https://www.conf42.com/Cloud_Native_2021_Zan_Markan_need_for_speed_cicd_setup).

[Watch Ricardo Castro's talk](https://www.conf42.com/Cloud_Native_2023_Ricardo_Castro_cicd_builddeploy_automation)

[Watch the talk on YouTube](https://youtu.be/L5fnmRG9zdw).

## Watch the talk

[CI/CD > Build/Deploy Automation](https://www.conf42.com/Cloud_Native_2023_Ricardo_Castro_cicd_builddeploy_automation) at Conf42 Cloud Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

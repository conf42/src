# A shared staging queue can't keep up with your pull requests

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/cloud2024/staging-queue-vs-environment-per-pr

In short: Natalie Lunbeck (Shipyard) at Conf42 Cloud Native 2024 on replacing the shared staging queue with an ephemeral, production-like environment per pull request

Production deployment got containers, GitOps and autoscaling; pre-production mostly kept its four long-lived environments and a queue. At Conf42 Cloud Native 2024, Natalie Lunbeck, Software Engineer at Shipyard and primary author of the open source guide ephemeralenvironments.io, makes the case for a full-stack, production-like environment per pull request, and walks through the six properties such an environment needs to be worth having.

It is a 101, as the title says, and it comes from a company that sells ephemeral environments. The product barely appears, though; the talk is about the workflow.

## What's wrong with staging?

Her picture of the usual setup will be familiar: a handful of static environments for the whole team, coupled together and sharing dependencies, so that breaking staging can take the others down with it. Against that, the daily volume of pull requests. You open a PR, wait for review, merge to main, deploy to staging alongside the other fifteen branches that landed that day, and run end-to-end tests against the pile. Something breaks. You guess which change did it, open a fix, and go round the loop again. Days pass between a bug and its confirmed fix.

## What is an ephemeral environment?

The definition she uses, from the community guide: a short-lived, encapsulated deployment of an application, created automatically on every code change through GitOps. In practice: open a PR, the CI workflow spins up an environment, hands its URL to your end-to-end and integration tests (which need a real database, so the stack has to be full), and you learn about bugs within the time it takes the tests to run.

Natalie Lunbeck said at Conf42 Cloud Native 2024: "So instead of context switching, you can just kind of sit back, relax, wait for your test to fail and then go right back." Staging then only has to find conflicts between branches that were already tested on their own. She says Shipyard sees people deploying around 50% faster, and testing sometimes 40 times more often, which she admits sounds fake.

## The six pillars

The checklist is the most reusable part of the talk, useful whether you build or buy:

- **Dev workflow**: no overhead. Hook it to the Git provider, open a PR, get a link; every later commit on the PR updates the same environment.
- **Collaboration**: developers review against a running app, and product managers click through a feature instead of judging a screen share. QA can check out a single branch early instead of testing features in a bundle.
- **Testing**: point the existing CI/CD pipeline at the environment's URL for both automated and user testing, per feature and on every merge.
- **On demand**: GitOps first, no manual steps. Environments appear on significant changes and disappear on their own, so a colleague in a later time zone can spin one back up hours after you've shut it down.
- **Security**: isolated environments are safer, but still sanitise data (no PII in test data) and put SSO in front, through GitHub or Google, rather than writing your own auth.
- **Cost control**: a few static environments run 24/7 and sit idle most of that time. Environments that live a few hours each mean you can have many more at once and still spend less.

## Who should watch

Teams living with a staging queue who want the argument for moving off it, and platform engineers drafting requirements for a preview environment system. If you already run environments per PR, the pillars make a decent audit list, but there's little here you won't know.

## Related Conf42 talks

- Lucas da Costa on [a blueprint for staging and pre-production environments](https://www.conf42.com/Cloud_Native_2023_Lucas_da_Costa_staging_environments_blueprint_preproduction) at Conf42 Cloud Native 2023.
- Sorin Dumitrescu on [environments as a service for better developer experience](https://www.conf42.com/Cloud_Native_2023_Sorin_Dumitrescu_environments_aas_improve_dx).
- Yan Cui on [patterns for efficient serverless development](https://www.conf42.com/Cloud_Native_2024_Yan_Cui_patterns_efficient_serverless), at the same event.

[Watch Natalie Lunbeck's talk](https://www.conf42.com/Cloud_Native_2024_Natalie_Lunbeck_ephemeral_environments)

[Watch the talk on YouTube](https://youtu.be/um4Vh8DPhKM).

## Watch the talk

[Ephemeral Environments 101](https://www.conf42.com/Cloud_Native_2024_Natalie_Lunbeck_ephemeral_environments) at Conf42 Cloud Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

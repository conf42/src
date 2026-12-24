# A Google rollback SLO started at 40%, and a PM made that survivable

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/sre2023/rollback-slo-started-at-forty-percent

In short: Jayaganesh Kalyanasundaram (Google) at Conf42 SRE 2023 on what a dedicated product manager does for an SRE team, from user journeys to error budget fights

Jayaganesh Kalyanasundaram's team at Google set a 99.99% SLO on rollbacks in their CI/CD platform, measured from the click to a finished rollback, and found the real success rate was about 40%. His [Conf42 SRE 2023 talk](https://www.conf42.com/Site_Reliability_Engineering_2023_Jayaganesh_Kalyanasundaram_product_management) is about how a dedicated product manager helped them through that and similar moments, and why SRE teams that build internal platforms should think of themselves as product teams.

Kalyanasundaram, a Technical Lead at Google, walks through the four SRE principles one by one and shows where product management changed the outcome in each. It is a short, practical talk with one very good story in the middle.

## Whose definition of the rollback journey wins?

Principle one is SLOs with consequences. In the monolith days, one service-level measure covered the whole user experience. With microservices and platforms that monitor each service by default, SLOs tend to shrink to the boundaries of individual services.

His example is the rollback button. Engineers wanted to measure from the click until the right RPC reached the right system. Managers and tech leads wanted to wait for the workflow that performs the rollback to start. The product manager's view was that a rollback is a journey: the user clicks, and the rollback actually happens. Three teams, three definitions.

The PM's answer was a framework of written critical user journeys, an explicit document describing each journey end to end. That aligned everyone on what each SLO meant, and it became a way to measure product quality: if the product offers 15 journeys and SLOs govern five, two thirds of the product could break without anyone being alerted.

## How do you get the team off the pager?

Principle two: SREs must have time to make tomorrow better than today. Early on, the SRE team is the "pager monkey", and improvement needs error budget. If your SLO allows five minutes of downtime a month and you have burned four by day ten, there is one minute left for twenty days.

An error budget policy that stops feature work and redirects the team to reliability is the right call, and a hard conversation. So is announcing that a whole quarter goes to postmortem action items that have been ignored for two years. Kalyanasundaram argues these are conversations best had wearing the product manager's hat, and his PM handled the stakeholders.

## Why lower an SLO from four nines to 45%?

Principle three is the ability to regulate workload, which depends on a shared responsibility model and leadership buy-in. Here the rollback story continues. Over half the failures came from users who lacked permission to roll back that microservice; as he puts it, someone working on Google Search shouldn't be able to roll back a YouTube service. The product worked as designed, but users were still unhappy.

The fix was UX: a big red bar telling users they don't have access, so they stop trying. Until it shipped, the team loosened the SLO from four nines to 45%. "Having a target of 40% makes you look really bad before the upper management," Kalyanasundaram said at Conf42 SRE 2023. Getting management to accept that took stakeholder management, which is exactly the job of a PM.

The team also wrote launch requirements for its own internal SRE tools: integration tests, SLO coverage and named early-access customers before anything ships, so the product doesn't get brittle with each launch. On automation, he names four themes that recur across SRE teams, CI/CD, monitoring, capacity planning (a cricket match spiking traffic to YouTube is his example) and incident management, and argues that building them once as horizontal products saves every vertical team from maintaining its own.

## And blamelessness?

Principle four is that failure is an opportunity to improve. You have already paid the price in an outage, so write the blameless postmortem, share it widely, and treat human errors as system problems. The goal is better MTTD and MTTR, and ideally the action items mean you never meet that failure again.

His closing observation: across Google, senior engineers and leads often end up informally wearing the product management hat for SRE, and training them in it pays off.

## Who should watch

Teams that run internal platforms (CI/CD, deploy tooling, observability) and SREs who keep losing the feature-versus-reliability argument. The rollback SLO story alone is worth bringing to your next SLO review.

## Related Conf42 talks

- Fred Moyer on [SLOs and error budgets at scale](https://www.conf42.com/Observability_2023_Fred_Moyer_slos_error_budgets_scale).
- Ricardo Castro on [alerting on SLOs and error budget policies](https://www.conf42.com/Site_Reliability_Engineering_2022_Ricardo_Castro_alerting_slos_error_budget_policies) at Conf42 SRE 2022.
- Josh Armitage on [lean product development and SLOs](https://www.conf42.com/Site_Reliability_Engineering_2021_Josh_Armitage_lean_product_development_SLOs).

[Watch the talk on YouTube](https://youtu.be/-oGG-pYPWOg).

## Watch the talk

[Product Management in SRE](https://www.conf42.com/Site_Reliability_Engineering_2023_Jayaganesh_Kalyanasundaram_product_management) at Conf42 Site Reliability Engineering 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

# Write the pipeline before the feature, like you write the test first

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/cloud2021/automation-first-day-of-project

In short: Ricardo Miranda (Closer Consulting) at Conf42 Cloud Native 2021 on building CI/CD, infrastructure as code and test automation from day one

If your deployment automation gets built in the last sprint, it gets tested for the first time in production. At Conf42 Cloud Native 2021, [Ricardo Miranda](https://www.conf42.com/Cloud_Native_2021_Ricardo_Miranda_automation_is_where_a_project_starts), Big Data Consultant at Closer Consulting, made a short, sharp argument: treat automation the way TDD treats tests, and start it before the first line of feature code.

It is a brief talk, about ten minutes, and an opinion piece rather than a demo. That's a feature: the whole argument fits in one sitting.

## Why do services need more automation than a monolith?

He starts with the trade. A monolith tends to turn into a big ball of mud: tightly coupled, slow to change, and a newcomer can take years to really understand it. Its one advantage is that calls are cheap: no latency, no transport security, no service discovery. And it scales up, onto a bigger machine, which is slow, expensive, and sometimes impossible because the bigger machine doesn't exist.

Services flip that. Each one does one thing, a newcomer gets it in days, and you can rewrite one and benchmark it against the old version. Each scales out and in on its own. The complexity moves to coordination: contracts, discoverability, secure communication and a much harder deploy.

His wish list follows: loosely coupled services you can develop, maintain, test and deploy independently. The catch is the code that wish list demands. "The amount of code that you need to develop for your application increases much more than the functional requirements," Ricardo Miranda said at Conf42 Cloud Native 2021.

## What does the toolchain look like?

Nothing exotic, and that's the point:

- **Git** for everything, with one repository per service, the approach he says has worked best for his teams.
- **An automation server** such as Jenkins for builds, tests and deploys.
- **Artifactory** to store versioned artifacts.
- **Infrastructure as code**, such as Terraform, for everything from virtual machines to databases, tables and VPNs.

The flow: every merge to main publishes a new artifact version, and deploying is a script call that says which version goes to which environment. Testing goes well beyond unit tests: integration, acceptance, performance and security tests all have to be automated before anything reaches production.

## Humans are gatekeepers, not operators

His hard line is that no task belongs to a person. A human may approve a production deploy, but never performs it. The upside is that the works-on-my-machine anti-pattern disappears, because nothing runs on your machine but the IDE. Pipelines run the builds and tests; a red pipeline gives you a report, a green one means it's ready for production.

## Why start on day one?

Because automation is incremental, exactly like TDD's write a test, make it pass, refactor loop. On day one you might only need a build script and a little infrastructure code; as the application grows you add test stages, deployment stages and more infrastructure. He gives two reasons this beats bolting it on later. Coverage: building incrementally means nothing gets left behind, and the effort is far smaller than a big push at the end. And confidence: the automation layer is itself exercised against production from the start, so by the time the stakes are high it has, in his words, gained muscle.

## Who should watch

Tech leads kicking off a new service, and anyone who needs a short, quotable case for putting pipeline and infrastructure work in sprint one. If your team already ships everything through CI/CD from the first commit, this will confirm what you do rather than teach you something new.

## Related Conf42 talks

- Zan Markan on [a fast CI/CD setup](https://www.conf42.com/Cloud_Native_2021_Zan_Markan_need_for_speed_cicd_setup) at the same event.
- Ricardo Castro on [CI/CD build and deploy automation](https://www.conf42.com/Cloud_Native_2023_Ricardo_Castro_cicd_builddeploy_automation) at Conf42 Cloud Native 2023.
- Fabricio Buzeto on [Gall's law and building systems that work](https://www.conf42.com/Cloud_Native_2021_Fabricio_Buzeto_stonehenge_galls_law).

[Watch the talk on YouTube](https://youtu.be/Ii-Bc3D0aUc).

## Watch the talk

[Automation is where a project starts](https://www.conf42.com/Cloud_Native_2021_Ricardo_Miranda_automation_is_where_a_project_starts) at Conf42 Cloud Native 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

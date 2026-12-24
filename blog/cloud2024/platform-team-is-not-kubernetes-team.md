# Your platform team's job is DevEx, not running Kubernetes

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/cloud2024/platform-team-is-not-kubernetes-team

In short: Christian Denich and Robert Hoffmann (AWS) at Conf42 Cloud Native 2024 on working backwards from developers with DevEx, then GenAI development companions

Platform teams love to name themselves after what they run: the Kafka team, the Kubernetes team. At Conf42 Cloud Native 2024, Robert Hoffmann, Senior Solutions Architect at AWS, and Christian Denich, Customer Solutions at AWS, argue that this identity is where platform engineering starts to go wrong. Their alternative: compose cloud and SaaS, build only what you must, and spend the freed-up capacity measuring and improving developer experience, with GenAI development companions as one of the tools.

Robert Hoffmann takes the first half (platforms and the DevEx framework), Christian Denich the second (GenAI). Both work at AWS, and the demos show an AWS assistant, Amazon Q, so calibrate accordingly. The first half stands on its own regardless of vendor.

## How do platform teams end up in a downward spiral?

The starting point is Werner Vogels' 2006 rule, you build it, you run it, and the cognitive load it put on developers facing the sprawl of the CNCF ecosystem. Platforms fix that by centralising expertise while decentralising innovation, as Peter Gillard-Moss of ThoughtWorks put it. But Robert Hoffmann lists six steps of what he calls the downward spiral of platform engineering:

1. Prioritising the wrong work streams and features, because you are not close enough to your developers.
2. Reinventing the wheel with undifferentiated services.
3. Spending most of your resources operating them: your own Kubernetes clusters, your own Kafka clusters.
4. Clinging to those services when they should be deprecated, because the team's identity is attached to them.
5. Believing you are good at building abstractions, without designing for the moment they fail and dump the full stack trace on someone.
6. Only measuring the services you already have, which builds an echo chamber.

On identity he is blunt: "That's our job. It's not our job to run a Kubernetes cluster per se," Robert Hoffmann said at Conf42 Cloud Native 2024, the job being developer productivity. He also points viewers to Charity Majors' talk on the perils, pitfalls and pratfalls of platform engineering, and her line that a platform org should wrap and package infrastructure needs while running as little infra as possible.

## What does working backwards with DevEx look like?

The DevEx framework, from Abi Noda, Margaret-Anne Storey, Nicole Forsgren and Michaela Greiler (the people behind DORA and SPACE), models developers along three dimensions: feedback loops, cognitive load and flow state. Combine it with Amazon's working-backwards process (five customer questions, a press release and FAQ written before anything is built) and you get a concrete plan:

- **Perceptions first**, through surveys or interviews. Are you satisfied with how long it takes to validate a local change? How easy is it to debug production? What keeps you out of flow?
- **Workflow metrics** to ground those answers, such as code review turnaround and time to get a change to production, which catch teams that have settled into their misery.
- **KPIs** as north-star measures, such as the perceived ease of delivering software, to check that each change moves things the right way.

The output is a minimum lovable product, and it may be much cheaper than expected: a wiki page, a few well documented infrastructure as code templates, or room to try GenAI companions.

## Why a coding companion is not enough

Christian Denich brings the numbers. Citing McKinsey, he notes that about 75% of the estimated annual impact of GenAI comes from four functions, software engineering among them. Coding companions help (the slides quote 27% more likely to complete a task and 57% faster on average), yet he guesses adoption in German enterprises is below 20%.

Then the statistic that reframes the talk: "The typical developer only spends 4 hours and 21 minutes coding, and that's per week," Christian Denich said at Conf42 Cloud Native 2024. That is 52 minutes a day, and Gartner puts 73% of developer time on running and maintaining applications against 27% on innovation.

So the target is a development companion across the whole lifecycle. His demos show it summarising an app from internal documentation, drafting a Jira user story, checking whether services are allow-listed under the company's service control policies, planning and implementing a feature with tests, explaining a failed test as a permissions problem and generating the CLI command to fix it, and upgrading old Java code through a managed transformation job. He also introduces knowledge discovery efficiency, a 0 to 100 score for how much a developer still has to learn to finish a task.

The closing line ties both halves together: spend less time building the perfect abstraction, and let a companion explain the imperfect one.

## Who should watch

Platform leads deciding what to build next, and anyone who suspects their internal platform is measured by how many services it runs. The GenAI half is a product tour; the DevEx half is the keeper.

## Related Conf42 talks

- Asanka Abeysinghe on [platformless enterprise software engineering](https://www.conf42.com/Cloud_Native_2024_Asanka_Abeysinghe_embracing_platformless_engineering) at the same event.
- Edidiong Asikpo on [closing the developer experience gap](https://www.conf42.com/Kube_Native_2023_Edidiong_Asikpo_closing_developer_experience_gap) at Conf42 Kube Native 2023.
- Gal Bashan on [platform engineering as a product](https://www.conf42.com/DevOps_2023_Gal_Bashan_platform_engineering_product).

[Watch Christian Denich and Robert Hoffmann's talk](https://www.conf42.com/Cloud_Native_2024_Christian_Denich_Robert_Hoffmann_developer_productivity_platforms)

[Watch the talk on YouTube](https://youtu.be/WbCvi0YWqa4).

## Watch the talk

[Forget Developer Platforms, Think Developer Productivity!](https://www.conf42.com/Cloud_Native_2024_Christian_Denich_Robert_Hoffmann_developer_productivity_platforms) at Conf42 Cloud Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

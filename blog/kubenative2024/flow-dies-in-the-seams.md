# Your sprint is fast. The 120 days before it are the problem

Conf42 Blog, 2026-12-11. https://www.conf42.com/blog/kubenative2024/flow-dies-in-the-seams

In short: Chris Gallivan (Planview) at Conf42 Kube Native 2024 on why flow dies in the seams between teams, not in Scrum or productivity dashboards

Agile and DevOps made the build-and-release part of software delivery fast, and then everyone kept staring at it. At Conf42 Kube Native 2024, Chris Gallivan, Principal Flow Advisor at Planview, argues that most organisations look for flow in the wrong places (feature roadmaps, developer productivity dashboards, Scrum metrics) when it is actually lost in the seams between people and teams.

It is a no-Kubernetes, no-code talk about how work moves through a company, delivered by someone who clearly enjoys a music metaphor.

## Which flow are we talking about?

Gallivan starts by asking ChatGPT, and gets two definitions: flow as a personal state of being, where you can do no wrong, and flow as bringing valuable software to users sooner. His answer is that you need both. A person in flow tends to produce value, and an organisation will not deliver value faster unless its people actually feel that state.

## Frederick Taylor is still in the building

The history section explains where today's instincts came from. Frederick Taylor's 1909 principles of scientific management (find the most efficient way to do tasks, divide responsibilities, pay for performance, rigid hierarchy and surveillance) gave us, in Gallivan's telling, managers, consultants and RACI charts. Taylor's line that one type of person plans and another executes produced the two-box organisation: management in the tower, workers below.

Then the experiment. Gallivan asked managers why work is delayed and got inefficient processes, unproductive people, people not following the process, and people taking on too much WIP, which maps almost one-to-one onto Taylor. Workers blamed working on the wrong things, too many disparate demands, scope creep and too many number ones. Each side points at the other. His reply to the workers, "poor babies", is affectionate and pointed: no business stakeholder will dial back demand because engineering asked nicely.

## The streetlight is on the wrong 70 days

The streetlight effect is the core image: the man looks for his keys under the lamp because the light is better there. Agile and DevOps lit up one piece of the value stream and filled it with metrics. In his example a request spends 120 days in ideation, 50 in creation and 20 in release, so IT optimised the last 70 days and left the longest stretch in the dark.

## Features, productivity dashboards and Scrum are dead ends

Feature obsession runs into the debt spiral, a diagram he adapts from Gene Kim: push features year after year, debt, risk, toil and defects pile up, and feature work slows to a crawl. He says this is what killed Nokia. The way out is pausing feature work to pay down debt for months or years, which is hard because the people feeding features in get promoted for it. One of his clients made debt work and modernisation its strategy for two to three years.

Productivity dashboards get similar treatment. If 90% of software cost is maintenance and 70% of coding effort is understanding the code, making code easier to understand beats measuring keystrokes. And agency matters: "Humans feel the most energized when they feel some sense of agency over the work they're doing," Chris Gallivan said at Conf42 Kube Native 2024. Rigid Scrum delivers stories to an artificial cadence while, as one customer told him, the delivery of value looks the same as it did 20 years ago.

## Where flow actually goes to die

His better picture overlaps demand generation and demand fulfilment instead of separating them. A real delivery path runs through sales, marketing, business owners, product managers, product owners, designers, front-end and back-end engineers, release and support engineers, and every handoff is a seam. "If you don't manage the seams, that's where flow goes to die." The costly causes live there: nobody can schedule for fastest value alone, product-to-engineering handoffs are poor, unplanned work comes from both sides, and quality is everyone's problem.

He leans on Repenning and Sterman's 2001 paper, "Nobody Ever Gets Credit for Fixing Problems That Never Happened": the working-harder loop closes the gap with competitors quickly but not for long, while the working-smarter loop pays off only after a long feedback delay that impatient organisations cut short. Then the jazz: first-graders play their own part, a good Detroit club band listens to each other, and the value is in the space between the notes.

## The tips worth keeping

Measure value as the customer sees it, at the feature level rather than stories. Put your best engineers on design, since most of development is thinking. Track dependencies even though it is hard. Sequence work for fastest value first and finish before starting. Measure unplanned work and remove it. Be suspicious of averages such as average flow time. And choose working smarter, then be patient enough to wait for it.

## Who should watch

Engineering managers, product leads and anyone whose team ships fast and still hears that delivery is slow. Developers get a vocabulary for why their dashboards look green while customers wait. There is no tool walkthrough.

## Related Conf42 talks

- Steve Pereira on [flow engineering and value streams](https://www.conf42.com/DevSecOps_2022_Steve_Pereira_flow_engineering_boost_velocity_quality_happiness_value_stream) at Conf42 DevSecOps 2022.
- Giulio Vian on [technical debt as the right metaphor](https://www.conf42.com/DevSecOps_2022_Giulio_Vian_technical_debt_right_metaphor_continuous_update) at Conf42 DevSecOps 2022.
- Christian Denich and Robert Hoffmann on [developer productivity platforms](https://www.conf42.com/Cloud_Native_2024_Christian_Denich_Robert_Hoffmann_developer_productivity_platforms) at Conf42 Cloud Native 2024.

[Watch Chris Gallivan's talk](https://www.conf42.com/Kube_Native_2024_Chris_Gallivan_flow_process_optimization)

[Watch the talk on YouTube](https://youtu.be/F8j-6U4KfoM).

## Watch the talk

[Looking for Flow in All the Wrong Places](https://www.conf42.com/Kube_Native_2024_Chris_Gallivan_flow_process_optimization) at Conf42 Kube Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

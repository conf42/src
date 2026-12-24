# Before you bake in reliability, ask what it means to people

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/devops2023/reliability-starts-with-questions

In short: Ricardo Castro (FanDuel / Blip.pt) at Conf42 DevOps 2023 on starting a reliability engineering practice, from first questions to SLOs

Handed the job of implementing reliability engineering, most people reach for the Google SRE book and start copying. At Conf42 DevOps 2023, Ricardo Castro, Principal SRE at FanDuel / Blip.pt, laid out what he actually does instead: start by asking people what reliability means, then work through a set of habits, cultural and technical, that get a practice going and keep it running.

It is a practical playbook rather than theory, and it suits anyone who has just been given the title.

## Why not just do what Google does?

Castro's context is quick. The DevOps movement took shape around 2007 and 2008 and got its name around 2009, yet many organisations still struggle to implement it, because DevOps is a culture rather than a set of steps. When Google published the Site Reliability Engineering book in 2016, describing both a practice and a role, companies grabbed it as a recipe. The catch: the book covers a lot, and Google's problems are not most companies' problems, so translating it to your own reality is hard.

## The first two questions

Before any tooling, he goes around asking two things. Ricardo Castro said at Conf42 DevOps 2023 that he asks people "what does reliability mean to you and what does reliability mean to the organization?" The answers reveal people's expectations, whether a common language for reliability exists, and whether there is a mismatch between what engineers think and what the organisation wants. Ask enough people and you find clusters with different definitions, which tells you how to approach the rollout.

## Ask, expose yourself, then educate yourself

The first tips are about learning the company before changing it.

- **Ask questions.** "We mustn't be afraid to ask questions, no matter how stupid they might seem", in a meeting or in an incident. He uses the career cold start algorithm popularised by Meta's CTO: book 30-minute meetings and ask what you need to know to do your job, what difficulties you will run into, and who you should talk to next. Patterns appear, and you build a map of who does what.
- **Expose yourself.** Sit in meetings, incident bridges and incident reports. Listen far more than you speak, and take a lot of notes. The goal is empathy as much as knowledge.
- **Educate yourself.** The SRE book, Implementing Service Level Objectives by Alex Hidalgo, a Coursera course on reliability engineering taught by Google engineers, and local meetups where you can ask what worked and what did not.

## Earn trust, then make the work visible

Next comes earning a place. Attack recurring pain points early to reduce toil and prove value, but time-box it, or firefighting becomes all your team ever does. Make yourself available through a Slack channel, office hours or a mailing list, an open door policy for anything reliability related. Communicate extensively through talks, newsletters, documentation, blog posts and periodic surveys against a reliability maturity model, so reliability stays on people's minds and nobody thinks it is one team's job.

Make reliability work visible by tracking it with whatever the company already uses, Jira or Trello tickets and epics, in the same agile process, so it is never obscure. Find your niche: if a cloud engineering or DevOps team already owns an area, do not compete with it; pick something unowned, observability for example, and collaborate where you overlap. And promote independence with docs, videos, tools, CLIs, bots and training, so your team never becomes the bottleneck.

## The technical anchors

Three tips are about the engineering itself. Adopt a reliability framework, SLOs being the popular choice, so development and operations teams share a language and can prioritise: inside your reliability target, ship features; below it, invest in operational work. Get executive support by meeting executives regularly and backing claims with data, with DORA metrics as a translation layer between engineering and business outcomes. And invest in observability (metrics, logs, traces, continuous profiling) to improve time to detect and time to repair and to cut change failure rate, with OpenTelemetry and automatic instrumentation to get started quickly. He recommends the Observability Engineering book from the Honeycomb team.

None of these are one-offs, he stresses, and most run in parallel.

## Who should watch

Engineers starting or inheriting an SRE or reliability function, and managers who need to explain what that team will actually do in its first months.

## Related Conf42 talks

- Ricardo Castro on [alerting, SLOs and error budget policies](https://www.conf42.com/Site_Reliability_Engineering_2022_Ricardo_Castro_alerting_slos_error_budget_policies) at Conf42 SRE 2022.
- Joe Blubaugh on [SLOs](https://www.conf42.com/DevOps_2023_Joe_Blubaugh_bed_less_slo) at the same event.
- Julie Gunderson on [the road to reliability](https://www.conf42.com/Chaos_Engineering_2022_Julie_Gunderson_the_road_to_reliability) at Conf42 Chaos Engineering 2022.

[Watch Ricardo Castro's talk](https://www.conf42.com/DevOps_2023_Ricardo_Castro_baking_in_reliability)

[Watch the talk on YouTube](https://youtu.be/Lw7JZxh8dL0).

## Watch the talk

[Baking in Reliability](https://www.conf42.com/DevOps_2023_Ricardo_Castro_baking_in_reliability) at Conf42 DevOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

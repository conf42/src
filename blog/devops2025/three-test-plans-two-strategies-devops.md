# Three test plans and a risk-based strategy for DevOps QA

Conf42 Blog, 2026-12-07. https://www.conf42.com/blog/devops2025/three-test-plans-two-strategies-devops

In short: QA consultant Clara Ramos Gonzalez at Conf42 DevOps 2025 on test plans at company, project and SDLC level, plus shift-left and risk-based testing together.

DevOps teams like to say the pipeline is the test plan. Clara Ramos Gonzalez, a QA consultant with more than 14 years in the field, disagreed politely at Conf42 DevOps 2025: keep the continuous tests, but write test plans at three levels (organisation, project and SDLC) and run shift-left and risk-based testing side by side on top of them.

It is a structured, methodical talk about classic test management, applied to a world that ships every day. Her guiding line from the QA trade: for every development activity, there is a corresponding testing activity.

## Minimal documentation is still some documentation

Clara starts by placing QA inside the DevOps loop: continuous testing automates and validates every change, giving fast feedback and lower risk. Then she makes the case most agile teams avoid. DevOps relegates documentation to second place, she says, but minimal does not mean none, and the test plan is one of the documents you need. She walks through the 16 parts of a good one, from objectives and scope through risk assessment and mitigation, roles, schedule, defect tracking, environments, entry and exit criteria, automation, estimation, resources and deliverables.

## Three levels, one of them reusable everywhere

The core of the talk is splitting the plan into levels:

- **Organisational**: the overarching quality goals and standards, the industry and legal compliance you live under, the recommended methodologies and the tools in use across the company (JMeter for performance work, for example). If you have never written one, she says, start, because it becomes the baseline for every project.
- **Project**: the familiar one and the longest, with approach, entry and exit criteria, timeline, estimation, test cases and suites, risk analysis and responsibilities. Unique per project, built on the organisational standards.
- **SDLC**: tied to the delivery model (Scrum, Agile or here DevOps), written with project managers and developers, covering what testing happens at each CI/CD phase, automation strategy, acceptance criteria per iteration and non-functional testing. Shareable across every project that uses the same lifecycle.

The useful insight is that two of the three plans are written once and reused, which answers the usual objection that test plans slow DevOps down.

## Shift left until you hit static testing

On top of the continuous baseline, Clara runs two strategies. Shift-left means starting QA as early as possible, because the cheapest defect is the one caught in the phase that introduced it. She cites the industry figure that fixing a defect in development is 15 times cheaper than in production, and points out that projects do die of budget burned on late bugs. The earliest testing is static: tools such as SonarQube on code, and peer reviews of requirements, user stories, test scripts and code. Bring testers into design, and start performance and security testing early too.

## Then let risk decide the order

The second strategy is risk-based testing, and this is the section most worth stealing. Risk identification needs every relevant stakeholder in the room; Clara's favourite format is the risk workshop, with interviews, retrospectives and checklists as alternatives. Miss a risk or flag a non-risk and the whole strategy goes unused. Each risk then gets a level from likelihood and impact: a likely but low-impact risk is medium, an unlikely but critical one is still high.

Execution is ordered by that level, in one of two modes. Depth-first runs every test in strict descending risk order, robust but slow. Breadth-first runs the single highest-risk test for each feature first, giving stakeholders a quick read on the health of the whole product. Her teams start depth-first and switch to breadth-first as time and budget run down, which is honest about how projects actually end. Risk monitoring never stops, so you can always report residual risk for a go or no-go decision.

## Who should watch

QA leads and test managers building or defending a strategy in a DevOps shop, and engineering managers who want a vocabulary for "what did we test and why". It is a process talk with no tooling demo, so automation engineers looking for code will want something else.

## Related Conf42 talks

- [Harsh Mishra on shift-left chaos testing](https://www.conf42.com/DevOps_2024_Harsh_Mishra_shift_left_chaos_testing) at Conf42 DevOps 2024.
- [Dana Scheider on testing, QA and quality process](https://www.conf42.com/Golang_2021_Dana_Scheider_testing_qa_quality_process).
- [Vitali Shchur on the QA mindset in a startup](https://www.conf42.com/Chaos_Engineering_2025_Vitali_Shchur_qa_mindset_startup).

[Watch Clara Ramos Gonzalez's talk](https://www.conf42.com/DevOps_2025_Clara_Ramos_Gonzalez_test_management_strategies)

[Watch the talk on YouTube](https://youtu.be/hM-nqDBRuKs).

## Watch the talk

[DevOps Test Management Strategies](https://www.conf42.com/DevOps_2025_Clara_Ramos_Gonzalez_test_management_strategies) at Conf42 DevOps 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

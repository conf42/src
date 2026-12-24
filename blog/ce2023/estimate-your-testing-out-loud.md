# QA engineers should estimate testing, then say the number out loud

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/ce2023/estimate-your-testing-out-loud

In short: Grzegorz Niczyporuk (Swing Development) at Conf42 Chaos Engineering 2023 on why test estimation matters and how to defend it from "can you do it faster?"

Project managers ask developers how long a feature will take, and almost never ask the testers. Grzegorz Niczyporuk, QA Manager at Swing Development with more than twelve years in testing, used his Conf42 Chaos Engineering 2023 talk to argue that QA engineers should estimate their work, communicate the estimate loudly, keep it updated - and know how to defend it.

It is a non-technical talk about a professional habit, built on experience rather than formulas. He says up front that you can find the estimation methods on Google; what he offers is the approach.

## Why estimate testing at all?

He opens with fortune tellers. Poland, he says, has around 75,000 fortune tellers, bioenergy therapists and seers, and 56% of citizens use their services at $1 to $250 a visit. Yet in the QA job descriptions he read, test estimation never appears. His theory is blunt: nobody cared in previous projects, so testers stopped offering numbers.

Estimating is guessing, he admits, but guessing with rules. He gives four reasons it pays off: resource management (spare capacity on project A can support project B, and a tight deadline on A can borrow help), safety for the business, which knows when testing ends instead of wondering what the testers are doing, professionalism, because accurate estimates come from experience, and knowledge, because estimating forces you to understand what you actually test.

## What goes into the number?

The trap he keeps hitting: someone sees one test takes an hour, needs 20 runs, and writes down 20 hours. His analogy is a room of 100 people. One photo takes about 10 seconds. A photo of every person is not 1,000 seconds, because setup and teardown change. The sum of single task estimates is not the total.

A real estimate also includes the supporting work around execution: writing test cases, tracing them to requirements, reporting bugs and results, writing and discussing the test report. And it carries a buffer for what nobody can predict, from an unavailable environment to a requirement that turns out to be wrong.

## When and by whom?

When is not about project phase, but about what is happening around you. How stable are the test environments? He mentions a summer when the server room's air conditioning had to be shut down and the machines slowed. How stable is the application? Is half the team being pulled onto other projects, as happened during COVID-19?

Who should estimate: the QA engineers, ideally the experienced ones who know the project and the environment, though a newcomer can still estimate less accurately. Above all, people who are engaged and care about quality beyond the 8-to-4 shift. And the company culture matters: if nobody asks how long testing needs, be the one who starts telling them.

## Communicate, monitor, update

"The biggest sin about the test estimation or about the activities which we actually perform as a QA is the fact that we are not talking about this," Niczyporuk said at Conf42 Chaos Engineering 2023. Say it out loud, even if nobody asked: one week, a full 40 hours. Then track progress against it, as ISTQB foundation material says, and update it. He borrows the cone of uncertainty from SAFe: early estimates have wide margins, and they narrow as you run tests and learn. Telling your PM you need two more days two weeks before the deadline is a very different message from telling them the day before release.

## How do you answer "can you do it faster?"

Every PM, PO or Scrum Master will eventually ask. He offers four answers:

- **Tell them what they already know**, fortune-teller style: it is a new project, the test plan they agreed covers critical functions, the risks and client impact are real.
- **Add a buffer that can be cut**, so the manager gets a win. He admits it is not very elegant.
- **Ask for priorities**: accept the shorter window, ask what to focus on, and put that decision in the test report.
- **Use your own authority**: if your estimates have held over many deliveries, say so. "So I know that it will just take that much time," as he put it. He recommends this one most, because it builds your reputation as someone who knows what they are doing.

## Who should watch

QA engineers and test leads who never get asked for an estimate, or get theirs cut, and PMs who want to understand what a test estimate should contain. It is a talk about professional practice, not tooling or chaos experiments, despite the event it aired at.

## Related Conf42 talks

- Dana Scheider on [testing, QA and the quality process](https://www.conf42.com/Golang_2021_Dana_Scheider_testing_qa_quality_process) at Conf42 Golang 2021.
- Mesut Durukal on [quality assurance as a touchstone](https://www.conf42.com/DevOps_2024_Mesut_Durukal_quality_assurance_touchstone) at Conf42 DevOps 2024.
- Vitali Shchur on [the QA mindset in a startup](https://www.conf42.com/Chaos_Engineering_2025_Vitali_Shchur_qa_mindset_startup) at Conf42 Chaos Engineering 2025.

[Watch Grzegorz Niczyporuk's talk](https://www.conf42.com/Chaos_Engineering_2023_Grzegorz_Niczyporuk_test_estimation_fortuneteller)

[Watch the talk on YouTube](https://youtu.be/qwXpqlq40iE).

## Watch the talk

[Test estimation - how did I become a fortune-teller](https://www.conf42.com/Chaos_Engineering_2023_Grzegorz_Niczyporuk_test_estimation_fortuneteller) at Conf42 Chaos Engineering 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

# Automate the tester's hardest jobs, not every test case

Conf42 Blog, 2026-11-29. https://www.conf42.com/blog/ml2025/test-automation-utilities-not-full-coverage

In short: Capgemini test architect Sujeeth Manchikanti argues at Conf42 Machine Learning 2025 for small, reusable test utilities over chasing full automation coverage.

Test automation suites have a habit of becoming white elephants: expensive to build, expensive to feed, and not much use day to day. At Conf42 Machine Learning 2025, Sujeeth Manchikanti, Test Architect at Capgemini, proposed a different scope: stop trying to automate the whole test catalogue and build small, independent utilities that take the heaviest manual work off testers.

## Why automation keeps disappointing

Manchikanti traces automation from the simple record-and-replay tools of the early 2000s, through the Page Object Model and open-source frameworks of the 2010s, to today's self-healing scripts and visual recognition. The tools improved; the success rates, he argues, did not move much.

His figures on the common pitfalls are blunt. Teams attempting to automate more than 60% of test cases in the first year see a 78% failure rate. Teams managing over a thousand test cases spend four to five hours a week on maintenance. And 67% of automation projects fail because of poor test case selection. On the ground, he says, organisations expecting a full first-run pass rate see 62%, coverage targets of 80% land at 54%, and suites that are not maintained decay quickly.

## Counting the cost of the elephant

The white elephant metaphor carries the cost section. A suite is not done when it is built; it has to be fed every day. Manchikanti points to around 2.5 full-time engineers spent on maintenance in a typical project, plus tool licences, infrastructure, failed-run triage and migrations every time the technology shifts. The abstract puts annual automation infrastructure spend at $100,000 to $300,000 for many enterprises. His sharpest number: the cost per test case execution rising from $2 to $3 at the start to $8 to $10 within two years.

## Utilities with one entry and one exit

The proposal is what he calls the utility model. Each utility solves one painful testing job and has a clear entry and exit point. His example: validating a dataset of a million records might take a manual tester five or six days with sampling. A utility written in whatever technology suits the job, Python for instance, validates the whole set and returns the result in a standard format.

Utilities then plug into a keyword-driven enterprise framework with shared logging, so one utility's output can be the next one's input. That is the trick that keeps them small without making them isolated scripts nobody can chain.

Two strategic choices come with it. He focuses on API-level testing, since that is where most integration failures occur, and keeps separate tools for UI testing. And he deliberately reduces scope: instead of planning 100% automation and achieving a quarter of it, he defines a narrower target and automates all of that.

## What the narrower scope bought

Manchikanti reports an 85% reduction in maintenance cost, faster execution because database, API and UI layers are tested separately, sanity checks of an application in minutes, and utilities reused across teams. Independent utilities in his projects returned around 300% ROI within the first few months. Because the strategy is independent of the tool, migrating between tools later is less painful; he notes that assistants like GitHub Copilot make porting a utility to a new stack easier.

His implementation steps are simple: set clear objectives on what to automate, get stakeholder buy-in, implement gradually, define KPIs and track ROI, and keep watching execution results.

## Who should watch

QA leads and test architects whose automation suite is growing faster than its value, and engineering managers being asked to fund another framework rewrite. There is little machine learning in it despite the conference; it is a strategy talk about where automation effort pays.

## Related Conf42 talks

- Barkatul Mujauddin on [making API testing easy](https://www.conf42.com/Cloud_Native_2023_Barkatul_Mujauddin_api_testing), the layer Manchikanti prioritises.
- Liran Yushinsky on [LLM-as-judge for testing non-deterministic code generation](https://www.conf42.com/AI_Agents_2026_Liran_Yushinsky_testing_judge_codegen).
- Joe Skeen on [falling in love with unit testing](https://www.conf42.com/DevOps_2024_Joe_Skeen_love_unit_testing).

[Watch Sujeeth Manchikanti's talk](https://www.conf42.com/Machine_Learning_2025_Sujeeth_Manchikanti_automation_roi)

[Watch the talk on YouTube](https://youtu.be/zQp8vZAc3FM).

## Watch the talk

[Rethinking Test Automation: A Modern Approach to Managing Complexity and Enhancing ROI](https://www.conf42.com/Machine_Learning_2025_Sujeeth_Manchikanti_automation_roi) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

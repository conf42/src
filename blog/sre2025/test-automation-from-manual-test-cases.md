# Generate test automation from the manual test case itself

Conf42 Blog, 2026-12-01. https://www.conf42.com/blog/sre2025/test-automation-from-manual-test-cases

In short: Sujeeth Manchikanti of Capgemini at Conf42 SRE 2025 presents a tool-agnostic framework that turns manual test cases into keyword-driven automation.

Most test automation dies of maintenance, not of bad ideas. At Conf42 Site Reliability Engineering (SRE) 2025, Sujeeth Manchikanti, Test Architect at Capgemini with about 15 years across manufacturing, banking, retail, telecom and CRM projects, presented his Universal Automation Framework (UAF), a tool-agnostic design that generates keyword-driven automation straight from manual test cases, so there is far less script code to rot.

This is a talk about the speaker's own framework, and he says so. Watch it for the architecture idea, which is portable whether or not you adopt UAF.

## The problem: code that tests code

Manchikanti's diagnosis is blunt. Testing takes a large share of project cost, and test automation is writing one piece of code to test another. As the application grows, so does the test code, until it becomes unmanageable. Testers are not professional developers, and developers rarely bring a tester's creativity. Add tool fragmentation across the stack, scripts constantly under maintenance and the skills needed to hold it together, and he calls test automation, as practised today, a loss-making business.

He is also explicit that he does not think AI is close to replacing software testing, because testing is creative work.

## Virtual application modelling

The core idea is a virtual application. The pipeline goes:

1. **A tool-agnostic object repository** describes the application's UI elements, built with existing open source tools.
2. **The framework generates a virtual application** from that repository. Manual testers write test cases by entering data, validation points and sequences into this model instead of free text.
3. **Routines** capture repeated steps, so common flows are picked rather than retyped.
4. **A keyword-driven data sheet** is generated from what the tester entered.
5. **A generic framework**, small and common to most automation stacks, executes that sheet through whichever automation tool you already use.

The pay-off is what he calls instant automation: update the manual test case and the automation is ready, with no script edits. Because nearly every automation tool can run a keyword-driven framework, the tool becomes a plug-in rather than the centre of the design. Reporting is generic too, saving results down to leaf level for any third-party reporting tool.

## What it changes for teams

The organisational argument is as strong as the technical one. With one standard core framework, people can move between projects knowing only the functional side plus basic troubleshooting. One central architect maintains the framework instead of a lead per team. Licences drop because tools are used for less of the development time.

He shares figures for maintenance reduction, development speed, coverage and cost from his implementations, plus three short case summaries from financial services, healthcare and retail clients. They come from the speaker's own projects, without client names, so read them as practitioner reports rather than independent benchmarks.

## Where AI fits, in his view

Manchikanti's future section puts AI around testing rather than in place of it: generating tests from usage patterns, migrating scripts between tool versions or technology stacks, predicting failure points from reports, and using the saved time for harder work such as IoT device testing across many devices.

## Who should watch

QA leads drowning in brittle UI scripts, and SRE or platform teams who own the release pipeline and want test coverage that does not collapse every sprint. If you already run a mature keyword-driven framework, the virtual application layer is the part that is new.

## Related Conf42 talks

- [Tackling Flaky Tests: Strategies for Reliability in Continuous Testing](https://www.conf42.com/DevOps_2025_Mike_Morgan_testing_flaky_strategies) by Mike Morgan deals with the other half of automation pain.
- [API Testing Made Easy](https://www.conf42.com/Cloud_Native_2023_Barkatul_Mujauddin_api_testing) by Barkatul Mujauddin covers a layer UAF also targets.
- [Falling in love with Unit Testing!](https://www.conf42.com/DevOps_2024_Joe_Skeen_love_unit_testing) by Joe Skeen is the developer-side counterpart to the shift-left point.

[Watch Sujeeth Manchikanti's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Sujeeth_Manchikanti_building_resilient_test)

[Watch the talk on YouTube](https://youtu.be/mCGCrUDcERQ).

## Watch the talk

[Building Resilient Test Automation: A Universal Framework for SRE Success](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Sujeeth_Manchikanti_building_resilient_test) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

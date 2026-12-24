# Software quality has a quality problem, and openness might fix it

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/sre2022/open-your-tests-like-your-source

In short: Andrew Knight (Applitools) at Conf42 Site Reliability Engineering 2022 on Open Testing, sharing tests, results and suites the way we share source code

We open-source our code but lock our tests behind company doors. At Conf42 Site Reliability Engineering 2022, Andrew Knight, Developer Advocate at Applitools and director of Test Automation University, made the case for Open Testing: share the tests themselves, their results and eventually whole reusable test suites, to get the same benefits open source gave developers.

It's a talk of ideas rather than tooling, and Andrew says so: the goal is to start conversations.

## What did open source teach a calculator kid?

Andrew builds his argument from three personal lessons. On a TI-83 Plus in high school, TI-BASIC programs couldn't hide their source, so every program copied over a link cable could be opened and studied: open source helps me learn. In college, JUnit showed him that free code written by others could carry his own project: open source helps me become a better developer. And after he and his team released Boa Constrictor, a .NET implementation of the Screenplay pattern, in October 2020, community pull requests added interactions his own company then used: open source helps me become a better maintainer.

## Why does testing need this?

His diagnosis is the line of the talk. "Software quality has a big problem with quality," Andrew said at Conf42 Site Reliability Engineering 2022. Test repositories are full of copy-pasted setup steps, static variables and singletons instead of dependency injection, flaky suites where a 90% pass rate counts as a good day, and tests that cover nothing valuable. Because tests are private, nobody can show good practice at scale, and tutorials are toy examples.

## How open can testing get?

He lays out a ladder, starting from the worst case: testers alone own the test cases and the automation, and everyone else sees only failure percentages and bug reports.

1. **Openness in collaboration.** The three amigos (business, development, testing) shape features together with question storming and example mapping. His Q2 colleague Steve started booking half-hour example mapping sessions, once dropped a story with no business value and saved two weeks of work, and ended up switching to a software engineer in test role.
2. **Specification by example and living documentation.** Example cards get refined into Gherkin's Given-When-Then, which works as requirements, acceptance criteria, test cases, automation and documentation at once. SpecFlow+ LivingDoc turns those scenarios into a searchable site with pass/fail results that non-programmers can read.
3. **Sharing tests and results with customers.** At Q2 his team shared that LivingDoc report with specific PrecisionLender customers every two-week release; even a vice president could read it, and it built trust without exposing automation code. The catch: public results only help if they can be trusted.
4. **Sharing tools and frameworks.** Already true for JUnit, pytest, Selenium, Playwright and the rest.
5. **Shared test suites for common behaviour.** Every shopping cart works the same way, so why does every team rewrite the same cart tests? He imagines machine learning models that learn common workflows and generic suites, which he calls ROAST (run-on-any-system tests), for login, search, cart and payment, which might cover a quarter, a third or half of what's worth testing.

## Should anything stay closed?

He raises security himself: fully open tests might reveal vulnerabilities, and visible coverage gaps might invite attackers. He has no answer and says so. He ends with three questions for your team: how open is your testing today, what small step could you take (try example mapping, join a mob session), and what would radical openness look like. Openness is a means to an end, and the end is quality.

## Who should watch

Test leads and SDETs, and SREs who rely on test signals they can't see. Readers who want a framework walkthrough should look elsewhere; this is the argument for a culture change.

## Related Conf42 talks

- Andrew Knight on [visually testing components](https://www.conf42.com/JavaScript_2022_Andrew_Knight_visually_testing_components) at Conf42 JavaScript 2022.
- Andrew Knight on [visual AI testing](https://www.conf42.com/Machine_Learning_2022_Andrew_Knight_visual_ai_testing) at Conf42 Machine Learning 2022.
- Catalin Tudose on [BDD with JUnit 5 and Cucumber](https://www.conf42.com/Enterprise_Software_2021_Catalin_Tudose_bdd_junit_5_cucumber).

[Watch Andrew Knight's talk](https://www.conf42.com/Site_Reliability_Engineering_2022_Andrew_Knight_open_testing)

[Watch the talk on YouTube](https://youtu.be/Nujr7EKBTS4).

## Watch the talk

[Open Testing: What if we open our tests like we open our source?](https://www.conf42.com/Site_Reliability_Engineering_2022_Andrew_Knight_open_testing) at Conf42 Site Reliability Engineering 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

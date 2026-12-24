# A passing test can be the most dangerous result in your pipeline

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/devops2024/green-tests-can-hide-silent-horrors

In short: Mesut Durukal (Indeed) at Conf42 DevOps 2024 on QA in DevOps - fast, reliable, maintainable tests, plus test design that catches the bugs coverage misses

Everyone complains about the red test that shouldn't be red. Mesut Durukal, QA Lead at Indeed, spends part of his Conf42 DevOps 2024 talk on the opposite case: the green test sitting on top of a real bug. His frame for QA in DevOps is two axes, speed and quality, and he shows how test execution time, flakiness and maintainability decide the first, while test design and learning from escaped bugs decide the second.

It is a broad, practitioner-level tour of what a QA lead measures and fixes, aimed at teams moving from seasonal releases to continuous delivery.

## Why does QA belong inside DevOps rather than after it?

His picture of QA is a bridge between the customer, product owners and developers: find out what users actually expect, find out what the developers actually built, and get both on the same page. Continuous delivery raises the stakes. Every release candidate needs checking for performance, usability and maintainability, not only functional correctness, and that only scales with automation and early QA involvement. Leave QA out of the process and those quality dimensions go unchecked until production.

He ties QA metrics to the DORA view of the product: speed of delivery and quality of delivery. On the speed side his slides list features waiting for test, average execution duration and flaky test retries. On the reliability side: escaped bugs, customer feedback and incidents from production.

## Speed: slow, flaky and fragile tests all stop the pipeline

- **Execution time.** "So execution of test cases is directly affecting the delivery time," Mesut Durukal said at Conf42 DevOps 2024. Profile the slow tests, delete unnecessary waits, and make tests independent so the suite can be split and run in parallel.
- **Reliability.** Flaky tests mean retries, and retries mean a longer run. Every failing test also halts the pipeline while someone decides whether it is a real bug or a false alarm.
- **Maintainability.** While a broken test is being fixed, delivery waits. His example is UI automation: when a page layout changes, locators kept outside the spec files (his slide shows a `data-test-id` selector) get updated in one place. Remove duplication so every fix has a single source of truth.

## The four boxes of a test report

His reliability grid is worth keeping on a sticky note. The feature is fine and the test passes: no problem. The feature is broken and the test fails: real bug. The feature is fine and the test fails: false alarm. The feature is broken and the test passes: what he calls a silent horror, the case that ships the bug to production and costs more later.

Both bad boxes usually trace back to test smells, the test-code equivalent of code smells, around coverage and maintainability. His fix is quality gates for test code as well as product code: static analysis and peer review before a new test is merged into the framework.

## Quality: coverage numbers don't catch escaped bugs

You can have fast tests and 100% coverage and still get bugs reported from production. His explanation is the verification versus validation gap: checking what was implemented is not the same as checking what was supposed to be implemented. The remedies he lists:

- Keep test scope current after every feature and every refactor.
- Vary test data: not only integers and strings but doubles, not only positive values but negative ones, and run on the browsers, devices and operating systems users actually have.
- Use test design techniques such as equivalence partitioning and boundary value analysis for the corner cases.
- Try persona-based testing. His slide has three: an 83-year-old in APAC using a voice assistant (accessibility tests), a 34-year-old gamer in the EU who hates slow pages (functionality and performance), and a 19-year-old in the Americas juggling several browsers on mobile (cross-browser tests).

## Listen to your bugs

The last section is about monitoring. Chart bugs by severity and by component on dashboards, because raw data is hard to read. Then run postmortems on them: a bug carries information about a weakness in the process, and QA's job is not only to find bugs but to stop the next batch from being written.

## Who should watch

QA engineers and SDETs making the case for test-code quality, and DevOps engineers whose pipelines spend more time on retries than on deploys. It is a survey rather than a case study with numbers, so treat it as a checklist for your own suite.

## Related Conf42 talks

- Mike Morgan on [strategies for flaky tests](https://www.conf42.com/DevOps_2025_Mike_Morgan_testing_flaky_strategies) at Conf42 DevOps 2025.
- Mesut Durukal again on [test automation in agile teams](https://www.conf42.com/DevOps_2025_Mesut_Durukal_agile_automation_test) at Conf42 DevOps 2025.
- Siva Yachamaneni on [integration test automation](https://www.conf42.com/Machine_Learning_2025_Siva_Yachamaneni_testing_integration_automation) at Conf42 Machine Learning 2025.

[Watch Mesut Durukal's talk](https://www.conf42.com/DevOps_2024_Mesut_Durukal_quality_assurance_touchstone)

[Watch the talk on YouTube](https://youtu.be/RsGZudfRbio).

## Watch the talk

[Quality Assurance as a DevOps Touchstone](https://www.conf42.com/DevOps_2024_Mesut_Durukal_quality_assurance_touchstone) at Conf42 DevOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

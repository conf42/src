# Test automation is the baseline, not a bug-free guarantee

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/devops2025/test-automation-pitfalls-not-a-silver-bullet

In short: Mesut Durukal of Indeed at Conf42 DevOps 2025 on the pitfalls of test automation, from A/B instability and testability to slow suites and duplication.

A team bug bash can find plenty of issues in a product with a large automated suite, and that's the right outcome, not an embarrassment. At Conf42 DevOps 2025, [Mesut Durukal](https://www.conf42.com/DevOps_2025_Mesut_Durukal_agile_automation_test), Senior Quality Assurance Automation Engineer at Indeed, catalogued the ways test automation falls short in continuous delivery, and what to do about each one. His bottom line: automation is the baseline you can't ship without, and it still won't give you bug-free software.

It's a structured, experience-based talk from a QA practitioner. No single tool is pushed; the value is in the taxonomy of problems.

## Why automation, and why it isn't enough

Durukal starts with the case for automation that every team already makes. With commits landing almost daily, manual testing alone can't cover the scope. Automation saves time through parallel runs across machines, extends coverage with data-driven positive and negative cases, and makes possible what humans can't do at all, like load testing with many concurrent requests.

Then he turns it around: if a test passes, is the result reliable? And if every designed case is automated, does that mean you're catching every bug?

## Problems that come from the product

His first category is the nature of agile delivery. Features change after customer feedback, so tests written once need continuous maintenance, and he wants QA involved early to keep up. Instability comes from A/B testing and canary deployments: you can't know in advance which instance your test will hit, so assertions need to cope with more than one valid result.

Testability is the subtle one. His example is a subsystem that syncs when an object is created elsewhere, in a part of the system the tests can't touch. You can mock or fake the other side, but the better move is to ask developers for test-only interfaces that let you trigger the condition directly. Hardware modules and AI components make things harder again, since functional automation alone can't establish how well an ML model performs.

## Non-functional quality and the bug bash

Performance, responsiveness under load and usability matter as much as functionality, and automation doesn't cover them on its own. He's direct that infinite testing isn't possible and bug-free software doesn't exist, so the goal is to reduce escaped bugs and prioritise by severity. His team's bug bash, a dogfooding session where everyone used the product, surfaced several issues automation had not, which is exactly why manual and exploratory testing stay in the mix. He also suggests chaos testing to see how the rest of the system reacts when parts go down.

## Problems in the test code itself

The implementation section has the best war story. A tenant-creation feature had to send a notification email, and checking it on every run meant unique addresses and credentials. The team built an email relay that caught messages to a known address pattern and forwarded them to one inbox they controlled. It worked, and it took real effort to set up, which is his point about test environments being engineering work.

Maintenance gets the rest: slow suites that leave developers waiting hours on merge requests (fix with parallel runs and by cutting redundant steps), duplicated steps that should live in shared helper classes so a fix lands in one place, and bug reports that need solid evidence to separate false alarms from real defects.

His call to action is simple: list the problems in your own framework, because there is always room to improve.

## Who should watch

QA engineers, SDETs and developers who own test suites in a CI/CD pipeline, plus managers who think 100 percent automation is the finish line.

## Related Conf42 talks

- [Mesut Durukal on quality assurance as a DevOps touchstone](https://www.conf42.com/DevOps_2024_Mesut_Durukal_quality_assurance_touchstone) at Conf42 DevOps 2024
- [Gil Zilberfeld's Playwright in an hour](https://www.conf42.com/JavaScript_2024_Gil_Zilberfeld_26_playwright_automation_testing) at Conf42 JavaScript 2024
- [Pablo Chacin on shifting left chaos testing](https://www.conf42.com/Chaos_Engineering_2023_Pablo_Chacin_shifting_left_chaos_testing) at Conf42 Chaos Engineering 2023

[Watch Mesut Durukal's talk](https://www.conf42.com/DevOps_2025_Mesut_Durukal_agile_automation_test)

[Watch the talk on YouTube](https://youtu.be/fyx3x6MX7SU).

## Watch the talk

[Isn't Test Automation a Silver Bullet? The most common pitfalls](https://www.conf42.com/DevOps_2025_Mesut_Durukal_agile_automation_test) at Conf42 DevOps 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

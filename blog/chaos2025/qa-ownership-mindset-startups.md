# In a startup, QA should test the requirements before the code

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/chaos2025/qa-ownership-mindset-startups

In short: Vitali Shchur of Check Point Software at Conf42 Chaos Engineering 2025 on startup QA ownership, from requirement analysis to shared quality.

The cheapest bug is the one you catch in the requirements doc. At Conf42 Chaos Engineering 2025, [Vitali Shchur](https://www.conf42.com/Chaos_Engineering_2025_Vitali_Shchur_qa_mindset_startup), QA Engineer at Check Point Software, argued that a startup's QA engineer should act as part business analyst, testing the requirements before anyone writes code, while the whole team shares ownership of quality.

It's a short talk, more framework than war story, aimed at startups where one QA person faces a team of developers and a deadline.

## Two myths that cost startups

Shchur starts with the myths: testing slows us down, and QA is for finding bugs at the end. Both are expensive. Production bugs damage reputation, and a bad user experience drives churn, which is a heavier price for a startup than for a company with a brand to fall back on. The answer is shifting QA left: involve it from the start, so issues are caught when they're cheap.

## Quality is a team sport

The QA ownership mindset treats quality as a shared responsibility, not a role. Traditional QA sits in its own box at the end of the pipeline; ownership puts it into every role. His practical example: when a deadline is tight and test cases exist, developers can help run the full regression. Not every day, he notes, but sometimes it's the right call.

His three pillars are **collaboration** (all teams accountable for quality), **automation** (less manual testing, more efficiency) and **continuous improvement** (learning from failures and refining process).

## QA as a business analyst

This is the section worth your time. Poorly defined requirements lead to the wrong feature, built well. Shchur's checklist of what QA should catch before development:

- **Ambiguous language.** Words like fast or secure need a definition.
- **Conflicting requirements.** Business expectations that don't match technical feasibility or the system's design.
- **Missing edge cases.** Rare but critical user scenarios.
- **Incorrect business logic.** Assumptions that don't match real-world behaviour.

And the techniques for finding them: ask what if, map the user journeys to spot inconsistencies, compare with industry standards, and validate the logic with developers and product managers. A requirement that says the page must be fast is a bug report waiting for a date.

## Developers, automation and the pipeline

Developers own unit and integration tests, and pairing QA engineers with developers improves coverage. Automation should run at every stage of CI/CD for fast feedback, but he cautions that not everything should be automated. Tools he names: Postman for API tests, and Selenium, Cypress or Playwright for UI automation. Bugs are inevitable, so a strong tracking and triage process and real post-mortems matter as much as the tests.

## Measuring it

Three metrics close the talk: defect leakage rate (how many defects escape to production), test coverage of crucial scenarios, and deployment stability (do releases go smoothly or bring frequent bugs?).

## Who should watch

QA engineers at startups who want to move upstream into requirements, and founders or engineering leads deciding what their first QA hire should do. Experienced QA leads will find it familiar; the requirement-analysis checklist is the part to steal.

## Related Conf42 talks

- [Data QA Nightmares: A Journey from Broken Dashboards to Observability Maturity](https://www.conf42.com/Observability_2025_Chaitanya_Reddy_Krishnama_dashboards_qa_nightmares) by Chaitanya Reddy Krishnama at Conf42 Observability 2025.
- [Shift Left Cloud Chaos Testing on Your Local Machine!](https://www.conf42.com/DevOps_2024_Harsh_Mishra_shift_left_chaos_testing) by Harsh Mishra at Conf42 DevOps 2024, shift-left applied to resilience testing.

[Watch Vitali Shchur's talk](https://www.conf42.com/Chaos_Engineering_2025_Vitali_Shchur_qa_mindset_startup) or the [YouTube recording](https://youtu.be/iLyV2-fsMyk).

## Watch the talk

[The QA Ownership Mindset: Driving Startup Success](https://www.conf42.com/Chaos_Engineering_2025_Vitali_Shchur_qa_mindset_startup) at Conf42 Chaos Engineering 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

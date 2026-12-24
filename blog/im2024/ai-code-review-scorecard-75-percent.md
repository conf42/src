# AI code review, by the numbers it claims

Conf42 Blog, 2026-12-11. https://www.conf42.com/blog/im2024/ai-code-review-scorecard-75-percent

In short: Prakash Raj Ojha (BNY) at Conf42 Incident Management 2024 on how AI code review and AI-driven testing change speed, coverage and quality

Manual code review scales roughly as well as one senior engineer's patience. At Conf42 Incident Management 2024, Prakash Raj Ojha, Software Architect and Technical Lead at BNY, gave a compact overview of how AI tools such as Amazon CodeGuru and DeepCode take over the repetitive part of review and QA, and put a scorecard on it: up to 75% less review time, 35.7% better bug detection and development cycles a third shorter.

It is a short, high-level talk aimed at teams deciding whether to bring AI into review and testing, not a hands-on tool comparison.

## Why does manual review stop working?

His framing is about scale. Developers checking each other's code for bugs, performance bottlenecks and security holes works on a small codebase and gets inefficient as it grows. Human review is slow by nature, error-prone and resource-hungry, and the backlog of pull requests waiting for a reviewer is where delivery speed quietly goes to die.

AI review tools, in his description, scan thousands of lines in minutes and flag memory leaks, inefficient algorithms, improper error handling and security vulnerabilities, with feedback during development rather than after. They also learn from past reviews. "As the time goes, they get better and better," Prakash Raj Ojha said at Conf42 Incident Management 2024.

## What changes in testing?

The QA section is the more interesting half. He lists four things AI brings to testing:

- **Test case generation**, including diverse cases that cover edge cases and rare user behaviour, which predefined test suites tend to miss.
- **Test prioritisation** based on recent code changes, so the tests most likely to fail run first.
- **Self-healing tests** that adapt when the UI or code structure changes, instead of breaking on every renamed selector.
- **Defect prediction** from historical test data, pointing QA at the parts of the code most likely to hold bugs.

Predictive analytics shows up on the review side too: historical data used to predict bottlenecks and bugs before they ship, so developers can act before the incident rather than during it.

## What does the scorecard say?

His metrics of success, as presented in the talk:

| Metric | Figure he quoted |
|---|---|
| Bug detection rate | +35.7% |
| Development cycle time | -33.3% |
| Code review time | -75% |
| Test case generation time | -75% |

He adds that developers can write up to 50% more lines of code per day with AI support, and cites Amazon CodeGuru identifying 90% of critical issues in code, leading to a 50% reduction in downtime. The talk does not give sources or methodology for these figures, so treat them as the case for trying the tools rather than a benchmark you can hold a vendor to. Lines of code per day is also a metric any reviewer would raise an eyebrow at: more code is only good news if the review keeps up.

## The catch

He is honest about the costs. Teams have to invest in training and infrastructure to integrate AI tools into existing environments. A tool that learns from your unique codebase needs continuous maintenance, and the models need regular updates as they meet new coding patterns. None of that is free, and none of it happens by itself after the procurement meeting.

His outlook: AI embedded across the whole lifecycle, including CI/CD, predictive maintenance and automated code standardisation, with developers moving to the creative problem-solving that tools can't do.

## Who should watch

Engineering managers and tech leads building the case for AI review or test tooling, and QA leads curious about self-healing tests and test prioritisation. Engineers who already run AI review bots in their pipelines will find it familiar ground.

## Related Conf42 talks

- Shubham Singh on [AI code review](https://www.conf42.com/Python_2025_Shubham_Singh_ai_code_review) at Conf42 Python 2025.
- Israel Heringer on [efficient code reviews](https://www.conf42.com/DevOps_2024_Israel_Heringer_efficient_code_reviews_codebase) at Conf42 DevOps 2024.
- Andrew Knight on [visual AI testing](https://www.conf42.com/Machine_Learning_2022_Andrew_Knight_visual_ai_testing) at Conf42 Machine Learning 2022.

[Watch Prakash Raj Ojha's talk](https://www.conf42.com/Incident_Management_2024_Prakash_Raj_Ojha_33_code_review_automation)

[Watch the talk on YouTube](https://youtu.be/f2TUNuDSxac).

## Watch the talk

[AI-Driven Code Review and Quality Assurance: Transforming Software Development with Intelligent Automation](https://www.conf42.com/Incident_Management_2024_Prakash_Raj_Ojha_33_code_review_automation) at Conf42 Incident Management 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

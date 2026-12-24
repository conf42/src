# The business case for AI code review, with the caveats left in

Conf42 Blog, 2026-12-09. https://www.conf42.com/blog/js2024/ai-code-review-qa-numbers-hybrid

In short: Prakash Ojha (BNY) at Conf42 JavaScript 2024 on AI-driven code review and QA, the improvement figures behind it, and why to start small

Manual code review misses a lot, and AI review is pitched as the fix. At Conf42 JavaScript 2024, Prakash Ojha, Software Architect Technical Lead at BNY, made the business case for AI-driven code review and quality assurance: where manual review falls short, what AI adds to review and testing, the improvement figures he attributes to it, and a start-small adoption plan with humans kept in the loop.

It is a short, high-level talk. There is no JavaScript on screen and only one product is named, Amazon CodeGuru, so think of it as a briefing for a team lead deciding whether to pilot AI review, not a how-to.

## How much does manual review actually miss?

His starting point is the defect rate. Studies he cites find only 60 to 70% of defects with traditional methods, and he references a Cisco Systems study putting code review at about 60%. The 30 to 40% that slip through cost exponentially more the later they are found, especially after release. On top of that, review quality depends on who happens to review, and keeping test suites current is a manual slog.

## What does AI add to review and testing?

On the review side: pattern recognition for common issues such as memory leaks and subtler security vulnerabilities, NLP that reads documentation and comments, and real-time feedback while you code so problems are fixed before they turn into debt. "AI doesn't just automate tasks. It enhances them by applying sophisticated analysis to detect issues earlier and more effectively," Prakash Ojha said at Conf42 JavaScript 2024.

On the QA side, four capabilities:

- **Automated test generation** from code changes, so coverage follows the code.
- **Self-healing tests** that update scripts when the UI changes.
- **Intelligent test execution**, running the tests most likely to catch a bug first.
- **Predictive analytics** on historical test results to point QA at the riskiest code.

## Which numbers does he put on it?

A before-and-after table, presented as typical results rather than a study he ran:

| Metric | Before | With AI |
|---|---|---|
| Bug detection rate | 70% | 95% |
| Development cycle | 12 weeks | 8 weeks |
| Review time per 1,000 lines | 8 hours | 2 hours |
| Test coverage | 75% | 95% |

Test case generation drops from 24 hours to 6, bottleneck prediction accuracy rises from 60% to 85%, and developer output goes from 100 to 150 lines of code a day. For QA he cites up to 50% less testing time, and for case studies, Amazon CodeGuru cutting Amazon's application downtime by 50%, plus 60% better defect detection with AI static analysis in CI/CD and 60% fewer deployment failures.

The sources behind these figures aren't given in the talk, and lines of code per day is a metric most reviewers would like to see retired, so read the table as the shape of the argument rather than a benchmark to promise your manager.

## How should a team adopt it?

This is the part worth taking away. The challenges are upfront cost, a learning curve and the need for good training data. His answers: start small with linting or generating simple test cases, choose tools that improve as they see more data, and keep a hybrid model where AI flags issues and humans still decide. "Combine AI automation with human oversight to achieve better results," as he put it.

## Who should watch?

Engineering managers and tech leads building a case for an AI review pilot, who want the argument and its usual numbers in one place. Developers looking for tool comparisons, prompts or JavaScript examples should look elsewhere.

## Related Conf42 talks

- Prakash Raj Ojha on [code review automation](https://www.conf42.com/Incident_Management_2024_Prakash_Raj_Ojha_33_code_review_automation) at Conf42 Incident Management 2024.
- Shubham Singh on [AI code review](https://www.conf42.com/Python_2025_Shubham_Singh_ai_code_review) at Conf42 Python 2025.
- Sharon Barr on [GenAI dev tools for unit testing](https://www.conf42.com/JavaScript_2024_Sharon_Barr_63_genaidevtools_unittesting_automation) at Conf42 JavaScript 2024.

[Watch Prakash Ojha's talk](https://www.conf42.com/JavaScript_2024_Prakash_Ojha_49_aicodereview_automation)

[Watch the talk on YouTube](https://youtu.be/JEpYsIyEhpA).

## Watch the talk

[AI-Enhanced Code Review and Quality Assurance in JavaScript: Accelerating Development with Intelligent Automation](https://www.conf42.com/JavaScript_2024_Prakash_Ojha_49_aicodereview_automation) at Conf42 JavaScript 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

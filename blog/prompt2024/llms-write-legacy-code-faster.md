# LLMs are great at tests and terrible at refactoring

Conf42 Blog, 2026-12-09. https://www.conf42.com/blog/prompt2024/llms-write-legacy-code-faster

In short: Bohdan Snisar (ex-Revolut) at Conf42 Prompt Engineering 2024 on where generative AI helps the SDLC (tests, requirements, search) and where it breeds tech debt.

The autonomous AI software engineer is still a dream; an LLM that writes your edge-case tests is already here. At Conf42 Prompt Engineering 2024, [Bohdan Snisar](https://www.conf42.com/Prompt_Engineering_2024_Bohdan_Snisar_gepai_development_tools), a senior software engineer formerly at Revolut, walked through the software development lifecycle phase by phase, naming the tools he actually uses, and ended on the uncomfortable bit: unsupervised AI code ages into legacy faster than the human kind.

## Where does AI fit in the SDLC?

He sorts projects into four boxes: conventional systems built the conventional way, conventional systems built with AI-augmented tooling, AI products built the old way, and AI products built with AI tooling. The talk lives in the second box, which is where most teams with a Copilot licence are.

He points to a recent survey paper of research on LLMs in software engineering: most work targets development itself, followed by maintenance, requirements, design and management, and most tasks are about generation, then recommendation and classification. He suspects maintenance is the bigger prize, given how much software already exists.

As for fully autonomous engineers, Devin and the open-source SWE-agent exist, and by the benchmarks they don't work that well yet. Splitting the job into functions and automating pieces is the practical path.

## Can LLMs help before anyone writes code?

Yes, and this is the underrated part. People are bad at saying what they want, and LLMs are good at turning unstructured requirements into specifications or user stories. Because they carry generic knowledge, they can point at gaps in the requirements you didn't know were there, feeding follow-up questions. They can also classify functional and non-functional requirements out of sources like app-store reviews and turn them into half-refined tickets for grooming.

## Which tools earn their keep?

His honest field notes:

- **Replit** for prototyping: authentication, database access and the rest of the standard scaffolding come fast, but it's Python and JavaScript territory, weak on rarer or harder languages like Rust and on anything non-standard.
- **Cursor**, the VS Code fork, for code completion and targeted edits, though it struggles with big projects, so he copy-pastes code into it and back into his IDE.
- **GitHub Copilot Workspace** for search across specs, code and docs, good at merging information, shakier when it loses the wider context.
- **CodeRabbit** for pull request review, where he finds what it missed and it finds what he missed: a good combo.
- **Dosu** for answering and resolving GitHub issues from the codebase, sometimes without a human.

He also wants LLMs placing log statements with context, since developers tend to log wherever the last bug was.

## Why are tests the sweet spot?

Because the model imagines more edge cases than you do. He sees proven value in unit tests, Selenium end-to-end specs and synthetic test data. The worked example is Meta's paper on automated unit test improvement with LLMs (arXiv 2402.09171): generate candidate tests, pre-process, check they build, check they pass, then keep the ones that raise coverage and open a pull request.

His scorecard: good for boilerplate, small changes that don't touch many classes, tests and test data, unfamiliar tasks (CSS for backend developers) and integrated search over a data lake. Bad at changing complex code, refactoring and generating code across multiple classes. He is sceptical of the headline Java migration savings too, since Java's backward compatibility makes version upgrades mostly minor edits.

## What does it do to code quality?

He cites GitClear's analysis showing code churn rising since the LLM boom. Experienced developers can judge and fix what the model produces; newcomers often can't. If you follow the model without supervision, "It creates a legacy code quicker than people usually do," Bohdan Snisar said at Conf42 Prompt Engineering 2024. Generation is cheap; the maintenance bill arrives later.

## Who should watch

Engineering leads deciding where to spend AI tooling budget, and developers who want a practitioner's map rather than a vendor's. It's an overview with opinions, no deep demo; the test-generation and tech-debt sections are the ones to keep.

## Related Conf42 talks

- [Tomas Fernandez](https://www.conf42.com/Prompt_Engineering_2024_Tomas_Fernandez_llm_testing_applications) of Semaphore on testing LLM-powered applications, from the same event.
- [Yusheng Zheng](https://www.conf42.com/Prompt_Engineering_2024_Yusheng_Zheng_linux_llm_codebases) on using LLMs to understand Linux-sized codebases.
- [Israel Heringer](https://www.conf42.com/DevOps_2024_Israel_Heringer_efficient_code_reviews_codebase) on efficient code reviews at Conf42 DevOps 2024.

[Watch the talk on YouTube](https://youtu.be/Co2GQBtgOjk).

## Watch the talk

[GepAI in Development Processes and Dev Tools](https://www.conf42.com/Prompt_Engineering_2024_Bohdan_Snisar_gepai_development_tools) at Conf42 Prompt Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com

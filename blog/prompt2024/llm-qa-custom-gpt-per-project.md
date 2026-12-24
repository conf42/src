# Give every test project its own custom GPT, fed with the real docs

Conf42 Blog, 2026-12-08. https://www.conf42.com/blog/prompt2024/llm-qa-custom-gpt-per-project

In short: Ludovico Besana (Nearform) at Conf42 Prompt Engineering 2024 on using prompt engineering across QA, from test design to reports stakeholders can read.

Ask ChatGPT for Maestro or Playwright code and you often get an answer written for a version of the tool from a while back. At Conf42 Prompt Engineering 2024, Ludovico Besana, Senior Test Engineer at Nearform, showed his fix and a broader playbook for QA engineers: treat prompts like test code, with success criteria and evals, and give the model project-specific context through a custom GPT per project and per tool.

## What does success look like for a prompt?

He starts where a tester would: define measurable outcomes before writing anything. Decide what a good response looks like for your case, in accuracy, relevance, clarity or format, then set up evaluation methods to check prompts against it empirically. Start with a simple first draft and iterate; if you are stuck, Anthropic's console has a prompt generator.

He follows Anthropic's documented workflow: develop test cases, engineer a preliminary prompt, test it against the cases, refine, and share the polished prompt with the team once it consistently passes. That cycle is evals, and he is blunt about the alternative: writing every prompt from scratch means you never trust the outcomes.

His own example prompt casts the model as a test engineer with 10 years of experience, takes screenshots of a simple e-commerce site, and returns a table of test cases in the chat plus an Excel file to download.

## From hand-written prompts to managed ones

Traditional test automation struggles with limited adaptability, high manual maintenance and stability issues in CI/CD, which is where he sees prompts helping. Beyond zero-shot, few-shot and chain-of-thought prompting, he points to DSPy for structuring prompts as code with data-driven optimisation, and to PromptLayer for versioning prompts in one place, logging requests and tracking which version performs best.

## Why a custom GPT per project?

His practical habit: build a custom GPT for each project, loaded with user stories, technical details and screenshots, so answers are about your app rather than apps in general. Then do the same per tool. For Maestro he took every page of the official documentation, gave it to a custom GPT and told it to answer and generate code only from that. "The outputs that I, let's say receiving from this chatbot, are much way better than the single outputs that I will have when trying to prompt inside a single official page of ChatGPT," Ludovico Besana said at Conf42 Prompt Engineering 2024.

He adds that agents go further than copying prompt results by hand, since they can call APIs and pull live data, and that knowledge memory (the model remembering past prompts and outcomes) helps with sequential, multi-step test flows. His favourite techniques: few-shot, chain of thought and ReAct.

## Where does it fit in the QA cycle?

He maps it onto four phases:

- **Design**: score which test cases are worth automating first, and generate diverse user personas, such as someone using the site with one hand, for more inclusive coverage.
- **Implementation**: an XPath name suggester that names page components from screenshots, generators for varied test data, and tools that turn keyword-style prompts into Playwright code.
- **Reporting**: feed logs and framework reports in to spot recurring failures and prioritise fixes by risk.
- **Reading reports**: translate technical results into summaries stakeholders understand, and use the accumulated data to decide where to focus testing on new features.

## Who should watch

QA and test automation engineers who use ChatGPT ad hoc and want a more repeatable setup. It is a practitioner's tour of tools and habits rather than a framework with numbers; start small, as he says, because doing it all at once fails.

## Related Conf42 talks

- Tomas Fernandez of Semaphore on [testing the LLM apps themselves](https://www.conf42.com/Prompt_Engineering_2024_Tomas_Fernandez_llm_testing_applications).
- Mesut Durukal of Indeed on [quality assurance as a DevOps touchstone](https://www.conf42.com/DevOps_2024_Mesut_Durukal_quality_assurance_touchstone).
- Gil Zilberfeld of TestinGil with [Playwright in an hour](https://www.conf42.com/JavaScript_2024_Gil_Zilberfeld_26_playwright_automation_testing).

[Watch Ludovico Besana's talk](https://www.conf42.com/Prompt_Engineering_2024_Ludovico_Besana_promptengineering_automation_quality)

[Watch the talk on YouTube](https://youtu.be/dZIKsjfEFUQ).

## Watch the talk

[Prompt Engineering for Test Automation: Enhancing AI-Driven Quality Assurance](https://www.conf42.com/Prompt_Engineering_2024_Ludovico_Besana_promptengineering_automation_quality) at Conf42 Prompt Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
